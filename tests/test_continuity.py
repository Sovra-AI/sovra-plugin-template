"""Exercise the template's actual UI with a bounded in-memory host."""
import asyncio
import copy
import json
from pathlib import Path
from playwright.async_api import async_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = 'http://sovra-template.test/'


async def journey(browser, dark):
    value, revision = {}, 0

    async def host(source, method, args):
        nonlocal value, revision
        if method == 'save':
            assert args[1] == revision, 'stale saves must not overwrite work'
            assert len(json.dumps(args[0]).encode()) < 65536
            value = copy.deepcopy(args[0])
            revision += 1
        else:
            assert method == 'read'
        return {'value': copy.deepcopy(value), 'revision': revision}

    context = await browser.new_context(viewport={'width': 951, 'height': 669}, color_scheme='dark' if dark else 'light')
    await context.expose_binding('__host', host)
    await context.add_init_script('window.sovra = Object.freeze({readState:()=>__host("read",[]),saveState:(value,revision)=>__host("save",[value,revision])});')

    async def serve(route):
        name = route.request.url.removeprefix(ORIGIN)
        assert route.request.url.startswith(ORIGIN) and name in ('index.html', 'app.js', 'styles.css')
        await route.fulfill(body=(ROOT / 'workspace' / name).read_bytes(), content_type={'.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css'}[Path(name).suffix])

    await context.route('**/*', serve)
    page = await context.new_page()
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    try:
        await page.goto(ORIGIN + 'index.html')
        notes = page.get_by_label('My notes', exact=True)
        await expect(notes).to_be_enabled()
        await notes.fill('Keep this draft while I close and open the phone')
        await notes.evaluate('el => el.setSelectionRange(5, 15)')
        for width, height in [(466, 678), (951, 669), (669, 951), (915, 360), (466, 678)]:
            await page.set_viewport_size({'width': width, 'height': height})
            await page.evaluate('new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)))')
            await expect(notes).to_be_visible()
            await expect(notes).to_be_focused()
            await expect(notes).to_have_value('Keep this draft while I close and open the phone')
            state = await notes.evaluate('el => ({top: el.getBoundingClientRect().top, bottom: el.getBoundingClientRect().bottom, height: innerHeight, start: el.selectionStart, end: el.selectionEnd})')
            assert state['top'] >= 0 and state['bottom'] <= state['height'], state
            assert (state['start'], state['end']) == (5, 15), state
        await expect(page.get_by_role('button', name='Watchlist & notes', exact=True)).to_have_attribute('aria-pressed', 'true')
        await page.set_viewport_size({'width': 951, 'height': 669})
        quantity = page.locator('#order-quantity')
        await quantity.fill('7')
        await page.set_viewport_size({'width': 466, 'height': 678})
        await expect(quantity).to_be_visible()
        await expect(quantity).to_be_focused()
        await expect(quantity).to_have_value('7')
        await expect(page.get_by_role('button', name='Practice', exact=True)).to_have_attribute('aria-pressed', 'true')
        await page.set_viewport_size({'width': 951, 'height': 669})
        await page.locator('#chart').focus()
        await page.locator('#chart').press('Home')
        inspected = await page.locator('#candle-detail').inner_text()
        await page.set_viewport_size({'width': 466, 'height': 678})
        await expect(page.locator('#chart')).to_be_visible()
        await expect(page.locator('#candle-detail')).to_have_text(inspected)
        await expect(page.get_by_role('button', name='Chart', exact=True)).to_have_attribute('aria-pressed', 'true')
        assert not errors, errors
    finally:
        await context.close()


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel='chrome', headless=True)
        try:
            for dark in (False, True):
                await journey(browser, dark)
            print('PASS: template drafts, selection, editing visibility and active panel survive fold/rotation in both themes')
        finally:
            await browser.close()


if __name__ == '__main__':
    asyncio.run(main())
