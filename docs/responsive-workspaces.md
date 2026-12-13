# Workspaces that fit the person’s screen

A plugin installs once. The same approved assets run inside the desktop harness and
paired native iOS and Android apps. People should never choose a “mobile version”,
configure a layout or lose a draft when opening a folding phone.

## Start with the working example

Edit `workspace/index.html`, `workspace/styles.css` and `workspace/app.js` in any editor.
Keep the viewport declaration, semantic labels, container queries and state-preserving
resize behavior when replacing the market example. No frontend framework or bundler is
required. The developer skill is [responsive-workspace](../.agents/skills/responsive-workspace/SKILL.md).
It is separate from the written skills that Sovra installs from `skills/`.

## Fit the available pane

Use `width=device-width, initial-scale=1` without disabling zoom. Use percentages,
flex/grid with `minmax(0, 1fr)`, `min-inline-size: 0` for shrinking children and rem-based
spacing. Let controls and long labels wrap. Use container queries for panels: a desktop
sidebar can be narrower than a phone. Pick breakpoints where the content stops fitting,
not from device model lists. The example keeps all panels on a wide canvas and gives
small panes clear Chart, Watchlist & notes and Practice controls.

The workspace root fills its available width. Limit line length on prose, not on the
whole tool. A native host owns its navigation, safe area and WebView bounds. CSS cannot
expand an iOS sheet. Compare the native window and WebView bounds before changing CSS.
For an edge-to-edge web host, use safe-area inset padding with `env()`; do not add a
second inset when the native host has already kept the browser inside the safe area.
Do not use fixed screen dimensions, device detection, negative margins, or `overflow-x:
hidden` to mask clipped content. A wide data table can scroll within a labelled region;
the rest of the page must reflow without horizontal scrolling.

## Keep work through change

Keep the same browser, DOM nodes and state when resizing, rotating or folding. Store
presentation selection separately from saved domain data. The example remembers the
panel containing the focused field or touched chart and uses two animation frames to
reveal the editor after layout settles. It observes both window and VisualViewport
resize events. Preserve the selection; do not refocus/reset inputs on every render.

Virtual keyboards reduce the visible viewport independently of the layout viewport.
Prefer normal document flow, scrollable content and flexible height over fixed footers
or `100vh`. If a full-height region is needed, use a fallback plus dynamic viewport units
and check the real keyboard. Keep the editor and its save feedback reachable when the
keyboard is open; a short viewport need not show the whole form at once. Test selection,
IME composition and multiline notes, not just button clicks.

The host can disconnect while a save is in flight. Keep the draft, explain the failure,
and allow deliberate recovery. Use `saveState(value, expectedRevision)` and wait for its
result before saying Saved. Never overwrite a newer revision or replay a mutation with
an unknown outcome. Native Close/Reopen confirmations remain the host’s responsibility.

## Accessible interaction

Use buttons, labelled inputs, headings and meaningful status messages. Preserve keyboard
order and visible focus. Use at least 44 CSS px touch targets, enlarging with text size;
small checkbox graphics need a large clickable label. Input text should be at least
1rem, with a readable default, rather than forcing phone users to zoom to type. Keep
both themes, reduced motion and browser zoom. Avoid relying only on hover or colour.
Long translated labels, empty results and error messages must fit too.

## Verify before sharing

The included browser test runs the real assets against a bounded in-memory host. It
checks draft/selection/panel continuity, save outcomes, full-width geometry and reflow
at 320, 360, 466, 669, 951, 1024 and 2560 CSS px, normal and doubled text, both themes. It also checks a narrow pane within a wide
window, a failed save with the draft retained, explicit retry and the reopened saved copy.
320 CSS px covers the reflow width of a 1280 px window at 400% zoom; this is not a claim
of a complete accessibility audit. Add your new controls and outcomes to the test.

Check intermediate widths, short landscape windows and narrow desktop containers.
Inspect screenshots at the smallest phone, folded/unfolded Duo and a large tablet.
Exercise every panel, long notes, empty/loading/error/retry states and a failed save.
On native apps, use Development MCP: inspect, select a current real target, act, then
inspect the completed result. Keep editing while folding/rotating; save, close/reopen,
and verify the same data on another device. Test a real software keyboard and text
scaling. Browser viewport emulation cannot establish native presentation or continuity.
Never call untested devices supported solely because a screenshot looks right.

## Sources and design decisions

Reviewed 2026-12-13. These sources inform the template; they do not make it possible to
promise that arbitrary future edits will automatically pass every device check.

- [web.dev: responsive basics](https://web.dev/articles/responsive-web-design-basics):
  viewport setup, flexible content and content-led breakpoints.
- [MDN: container queries](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries):
  adapt nested components to their allocated space.
- [MDN: VisualViewport](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport):
  visible viewport changes, including an on-screen keyboard.
- [W3C: reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow):
  narrow content without page-wide two-direction scrolling, with exceptions for tables/diagrams.
- [Apple: fullScreenCover](https://developer.apple.com/documentation/swiftui/view/fullscreencover(item:ondismiss:content:)):
  a native full-screen workspace avoids adaptive-sheet width limits on larger displays.
