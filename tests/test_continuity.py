"""Exercise the template's actual UI with a bounded in-memory host."""
import asyncio
import argparse
import copy
import json
from pathlib import Path
from playwright.async_api import async_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = 'http://sovra-template.test/'
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--browser', choices=('chromium', 'webkit'), default='chromium')
parser.add_argument('--screenshots', type=Path, help='Optional directory for the responsive gallery')
args = parser.parse_args()


async def journey(browser, dark):
    value, revision = {}, 0
    fail_save = False

    async def host(source, method, args):
        nonlocal value, revision
        if method == 'save':
            if fail_save:
                raise RuntimeError('Test computer is unavailable. Keep your draft and try Save now again.')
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
        background = await page.evaluate('getComputedStyle(document.documentElement).backgroundColor')
        assert (background != 'rgb(255, 255, 255)') == dark, background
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
        # Exercise content reflow rather than merely loading device-sized screenshots.
        # 320 CSS px also covers the reflow width of a 1280 px viewport at 400% zoom.
        for font_size in (16, 32):
            await page.evaluate('(size) => document.documentElement.style.fontSize = size + "px"', font_size)
            for width, height in [(320, 568), (360, 320), (466, 678), (669, 951), (951, 669), (1024, 768), (2560, 1080)]:
                await page.set_viewport_size({'width': width, 'height': height})
                for panel in ('Chart', 'Watchlist & notes', 'Practice'):
                    tab = page.get_by_role('button', name=panel, exact=True)
                    if await tab.is_visible():
                        await tab.click()
                    geometry = await page.evaluate('''() => {
                        const root = document.documentElement;
                        const main = document.querySelector('main').getBoundingClientRect();
                        return {width: root.clientWidth, content: root.scrollWidth, left: main.left, right: main.right};
                    }''')
                    assert geometry['content'] <= geometry['width'] + 1, (font_size, width, panel, geometry)
                    assert abs(geometry['left']) <= 1 and abs(geometry['right'] - geometry['width']) <= 1, geometry
                    if args.screenshots and width in (320, 951, 2560):
                        args.screenshots.mkdir(parents=True, exist_ok=True)
                        name = f'{args.browser}-{dark}-{font_size}-{width}-{panel.split()[0]}.png'
                        await page.screenshot(path=str(args.screenshots / name), full_page=True)
                tab = page.get_by_role('button', name='Watchlist & notes', exact=True)
                if await tab.is_visible():
                    await tab.click()
                await notes.fill('A long draft ' + 'unbroken-word-' * 80)
                await expect(notes).to_be_focused()
                await page.get_by_role('button', name='Save now', exact=True).click()
                await expect(page.locator('#status')).to_have_text('Saved on this computer.')
                assert value['notes'].startswith('A long draft ')
        # A narrow desktop pane must choose the compact layout even in a wide window.
        await page.evaluate('document.querySelector("main").style.width = "360px"')
        tab = page.get_by_role('button', name='Watchlist & notes', exact=True)
        await expect(tab).to_be_visible()
        await tab.click()
        fail_save = True
        await notes.fill('Keep this unsaved draft after a connection failure')
        await page.get_by_role('button', name='Save now', exact=True).click()
        await expect(page.locator('#error')).to_contain_text('Test computer is unavailable')
        await expect(notes).to_have_value('Keep this unsaved draft after a connection failure')
        assert value['notes'].startswith('A long draft '), 'failed saves must not replace the saved copy'
        fail_save = False
        await page.get_by_role('button', name='Save now', exact=True).click()
        await expect(page.locator('#status')).to_have_text('Saved on this computer.')
        await page.reload()
        await expect(notes).to_have_value('Keep this unsaved draft after a connection failure')
        assert not errors, errors
    finally:
        await context.close()


async def main():
    async with async_playwright() as p:
        browser = await (p.chromium.launch(channel='chrome', headless=True) if args.browser == 'chromium' else p.webkit.launch(headless=True))
        try:
            for dark in (False, True):
                await journey(browser, dark)
            print(f'PASS ({args.browser}): fold/rotation continuity, full-width reflow, 320–2560 CSS px, doubled text, both themes and saved drafts')
        finally:
            await browser.close()


if __name__ == '__main__':
    asyncio.run(main())
