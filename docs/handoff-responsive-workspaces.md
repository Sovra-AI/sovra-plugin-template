# Responsive workspace handoff — 2026-12-13

## Goal and current result

Improve this **existing** Sovra plugin template so a developer can use any editor to
build one sandbox UI for the desktop harness, iOS, Android, tablets and folding phones.
Keep drafts and focus through resizing and folding. Fix the native Duo landscape
presentation that restricted the workspace width. No new template repository was created.

The implementation is merged. Final physical verification of the current iOS build is
still outstanding; do not describe that check as passed.

| Repository | Feature branch | Tested implementation | Merged result |
| --- | --- | --- | --- |
| [sovra-plugin-template](https://github.com/Sovra-AI/sovra-plugin-template) | `feat/responsive-authoring-20261213` | `80b84a221bcca521ed2bce3df07585345b3a6d1f`, version **1.2.0** | [PR #4](https://github.com/Sovra-AI/sovra-plugin-template/pull/4), `98a6508378134dc41d7a9c6096be0dd0677046b2` |
| [SovraiOSNative](https://github.com/Sovra-AI/SovraiOSNative) | `fix/fullscreen-workspaces-20261213` | `7a9505551ae69265d543bfbe0d0c3289e43c2b20`, version **0.2.3**, build **202612132** | [PR #8](https://github.com/Sovra-AI/SovraiOSNative/pull/8), `8d7375e700f49c836a77c4f2c27e8e0ebbfe835d` |

This handoff is a documentation commit after the template's tested implementation.
The feature branches remain available; their implementation is already on `main`.
Start new implementation work from current `origin/main` in a separate worktree,
following that repository's `AGENTS.md`.

## Pick up on another computer

To inspect the exact feature and this handoff:

```sh
git clone --branch feat/responsive-authoring-20261213 https://github.com/Sovra-AI/sovra-plugin-template.git
git clone --branch fix/fullscreen-workspaces-20261213 https://github.com/Sovra-AI/SovraiOSNative.git
```

Read [AGENTS.md](../AGENTS.md), the
[responsive authoring skill](../.agents/skills/responsive-workspace/SKILL.md),
[responsive guide](responsive-workspaces.md), and [README](../README.md).
The iOS repository has its own `AGENTS.md`, development guide and
`docs/development-mcp.md`. The latter documents device setup and the bounded MCP tools.
Use your own signing setup and normal pairing flow on the new computer. Credentials,
pairing links, development tokens, app data and compiled binaries are not in these branches.

## What changed

- One developer skill, with `AGENTS.md`, `CLAUDE.md` and Copilot entry points, guides
  container-based layout, touch targets, accessible controls, keyboard visibility,
  safe areas, themes, error recovery and state preservation. It stays separate from
  installed user skills in `skills/`.
- The starter CSS wraps and shrinks controls at small widths and large text, fills its
  allocated pane, and supplies readable standalone light/dark fallback colours.
- `tools/update-workspace.py` refreshes and checks the declared workspace asset hashes.
- Chrome and WebKit tests exercise the real assets: 320–2560 CSS px, doubled text,
  both themes, narrow panes inside wide windows, fold/rotation continuity, failed saves,
  explicit retry and reopened saved notes. CI retains a screenshot gallery.
- iOS uses the production `WorkspacePresentation` full-screen cover and keeps its
  connection alive while the workspace covers the underlying screen. The same browser
  remains alive through display transitions. The native regression asserts both safe
  horizontal edges, browser identity, one workspace open, draft/focus/panel/market/point
  continuity and successful saves.

The guide links the researched web.dev, MDN, W3C and Apple sources. CSS cannot widen a
native sheet; the template and iOS changes address their respective layout boundaries.
Arbitrary future plugin edits still need their own tests; viewport emulation does not
prove real software-keyboard or physical fold behavior.

## Verification evidence

- Template implementation and merged-main CI passed:
  [implementation run](https://github.com/Sovra-AI/sovra-plugin-template/actions/runs/49061981336),
  [merged-main run](https://github.com/Sovra-AI/sovra-plugin-template/actions/runs/49062232149).
  Both browser engines, asset hashes, skill validation and local documentation links
  were checked; small/large-text and landscape screenshots were reviewed.
- Desktop Development MCP updated the existing installed template to **1.2.0** through
  the normal permission flow. A note retained focus while the native window changed
  from 1800×1094 to 720×800; text typed afterward persisted exactly. Close/reopen and
  restoration were exercised through real controls. Test notes were removed, previous
  trading notes restored, and window/search/temporary guest-session changes restored.
- iOS exact implementation [CI run 49067255761, attempt 2](https://github.com/Sovra-AI/SovraiOSNative/actions/runs/49067255761)
  passed the native Duo MCP journey and the full 20-size test/gallery gate. Selected
  smallest-phone, largest-tablet and landscape images were reviewed.
- The merged-source [run 49075490831](https://github.com/Sovra-AI/SovraiOSNative/actions/runs/49075490831)
  passed Duo MCP but was later cancelled when main advanced. Its full gate is **not** a
  completed result. The replacement [run 49078757320](https://github.com/Sovra-AI/SovraiOSNative/actions/runs/49078757320)
  **passed** at `8cbbda8f7b653df23c197c0cd3c8b6305141d572`, including both the Duo
  Development MCP journey and every supported screen-size gate. Changes since the
  feature merge were documentation and CI action updates. Green Dependabot runs are
  not app-test evidence.
- The template handoff commit `3d00d988f6fd63e0f58db831d6d747a6007fbe63` also passed
  [Check plugin run 49084515582](https://github.com/Sovra-AI/sovra-plugin-template/actions/runs/49084515582).
- GitHub artifact names can repeat across attempts. For implementation attempt 2,
  successful Duo artifact ID is `16656339088`; full-device artifact is `16660255584`.
  The tiny attempt-1 Duo artifact `16657310317` contains a capture error. Merged-source
  successful Duo artifact ID is `16660501194`. Artifacts may expire; PRs and source
  tests remain available.

## Remaining work

1. If main has advanced beyond the verified commits above, inspect the changes and
   corresponding app-test results before choosing a build. Both the exact feature
   head and the subsequent main app-test gate passed; do not mistake cancelled or
   unrelated runs for verification of a newer build.
2. Coordinate one owner for the connected physical Duo. Its installed app was replaced
   by an older build during another session. At handoff, **0.2.3 / 202612132** was restored
   from the signed, verified build without resetting app data. Recheck the installed
   version before testing; the device was still locked.
3. On a Mac with Xcode, use the iOS repository's documented build/install flow if needed.
   Keep the Duo unlocked and Sovra in front. Start the debug MCP with `sovra_launch`,
   then inspect. Keep a current desktop harness running with phone control enabled
   and the trading/template plugins installed and approved. Pair the new computer
   normally if needed; existing workspace data belongs to its paired computer.
4. Open the workspace through **Skills**. Record a temporary note's original value.
   Check outer-screen layout, then unfold, rotate and close the phone while keeping the
   workspace open. Confirm it spans the usable safe width, retains the same selected
   market/panel and draft, and accepts continued typing without refocusing. Check the
   real software keyboard and reachable save controls; MCP focus alone is insufficient.
5. Save, confirm completion, close/reopen and verify persistence and the same saved
   data from the paired desktop. Restore only test edits through real controls.
   Preserve user edits and normal close confirmations. Never edit app-state JSON to
   manufacture a successful result.
6. Record physical evidence and any remaining limitations. The final physical **0.2.3**
   journey has not passed yet. No additional source change is currently known to be
   necessary. If a failure requires a fix, add its regression and follow the repository's
   version/release and verification rules before publishing it.

## Related plugins

The working installed example is the separate
[sovra-trading-plugin](https://github.com/Sovra-AI/sovra-trading-plugin), with dependencies
on [sovra-market-data-plugin](https://github.com/Sovra-AI/sovra-market-data-plugin) and
[sovra-yahoo-finance-plugin](https://github.com/Sovra-AI/sovra-yahoo-finance-plugin).
It uses automatic daily currency data plus permitted manual Yahoo stock-history imports
and practice orders. It does not promise automatic Yahoo stock pricing or live brokerage
execution. The template's fictional market example remains useful offline for authors.
