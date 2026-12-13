---
name: responsive-workspace
description: Build or change a Sovra plugin workspace that adapts to desktop panes, phones, tablets and folding displays while preserving the person's work. Use for workspace HTML, CSS, interaction and layout tests in this template.
---

# Build one workspace for every screen

Read `docs/responsive-workspaces.md` before changing the workspace. Start from the
existing local HTML/CSS/JS; the host supplies the sandbox and approved bridge.

- Lay out from available container space, not phone names or orientation. Fill the
  host's usable width; constrain prose, not the entire interactive workspace.
- Keep one DOM and one state model across resize, fold, keyboard and theme changes.
  Never recreate a focused input or reopen the sandbox to change layout. Preserve
  draft, selection, active section, inspected chart point and pending save.
- Keep ordinary content within the container at 320 CSS px and 200% text. Let
  controls wrap; make only inherently two-dimensional content scroll horizontally.
  Do not hide overflow or shrink text to conceal a failure.
- Use semantic controls, visible labels/focus and touch targets at least 44 CSS px.
  Keep zoom available, themes readable and the active editor above the keyboard.
- Show loading, empty, saving, saved and recoverable-error states. Use revision-checked
  saves; never replay an ambiguous mutation or discard a draft on failure.
- Extend `tests/test_continuity.py` with the actual new user journey. Run
  `python3 tests/test_continuity.py` using the setup in the README. Inspect screenshots
  as well as assertions. Browser resizing does not prove native keyboard or fold behavior:
  use the desktop/iOS/Android Development MCP on real native presentations when available.
- Refresh declared hashes with `python3 tools/update-workspace.py`, then run it with
  `--check`. Record tested sizes, engines, native checks and any unavailable coverage.

A web page cannot widen a native sheet. If the document fills its viewport but the
phone leaves unused margins around that viewport, report/fix the native host
presentation separately; do not compensate with negative margins or oversized CSS.

Keep this developer skill out of `skills/`: that directory contains the capabilities
installed for the plugin's users. Root `AGENTS.md` and `CLAUDE.md` route coding assistants
here; an editor without instruction discovery can read this file explicitly.
