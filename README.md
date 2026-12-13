<div align="center">

<a href="https://github.com/Sovra-AI/SovraHarness"><img src="https://raw.githubusercontent.com/Sovra-AI/SovraHarness/main/crates/sovra-ui/assets/branding/sovra-logo.svg" alt="Sovra logo" width="72"></a>

<h1>Sovra plugin template</h1>

<p><strong>Give Sovra a new skill, then add a ready-to-use workspace with a safe market example.</strong></p>

<p>
  <a href="https://github.com/Sovra-AI/sovra-plugin-template/generate"><img alt="Use this template" src="https://img.shields.io/badge/Use%20this%20template-2ea44f?logo=github&logoColor=white"></a>
  <a href="https://github.com/Sovra-AI/sovra-plugin-template/actions/workflows/check.yml"><img alt="Check plugin" src="https://github.com/Sovra-AI/sovra-plugin-template/actions/workflows/check.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-blue"></a>
</p>

<p>
  <a href="#1-make-your-copy">Make your copy</a> ·
  <a href="#2-add-it-to-sovra">Add it to Sovra</a> ·
  <a href="#3-write-your-own-skills">Write a skill</a> ·
  <a href="#build-your-own-interactive-skill">Build a workspace</a> ·
  <a href="#check-before-you-share">Check it</a>
</p>

<img src=".github/readme/add-from-github.png" alt="Sovra's Plugins page with this repository's address pasted into Add from GitHub" width="860">

</div>

Start your own [Sovra](https://github.com/Sovra-AI/SovraHarness) plugin. This template
includes a written thank-you skill and a market workspace with candlesticks, a watchlist
and notes. Install it once from **Plugins**, review its permissions, then choose **Trading
workspace** on **Skills**. The same workspace and saved data are available on paired iOS
and Android phones. Prices are fictional; practice orders use sample money and never reach
a broker.

This template is open source under the [MIT License](LICENSE). Your copy is yours:
keep that license or choose another one.

## 1. Make your copy

1. Choose **Use this template** → **Create a new repository** at the top of this page.
2. Give it a name, for example `my-writing-helpers`.
3. Choose **Public**. Sovra can only add public repositories.

## 2. Add it to Sovra

1. In Sovra, open **Plugins** in the menu on the left.
2. Paste your repository's address, for example
   `https://github.com/your-name/my-writing-helpers`, into **Add from GitHub**.
3. Choose **Add from GitHub**. The plugin is added switched **off**.
4. Choose **What's included** to see its skills, then **Turn on**.

<p align="center">
  <img src=".github/readme/plugin-card.png" alt="This template added to Sovra and turned on, with Turn off, What's included, Check for update and Remove buttons" width="860">
</p>

Now ask Sovra something like *"Help me thank my neighbour for watering my plants"*
and it uses the thank-you skill. Both skills appear on **Skills** under **From plugins**. Choose **Open workspace**
to use the market example directly. A workspace needs no model or chat prompt.

When you change your repository later, choose **Check for update** in Sovra. It
shows what changed, and nothing changes until you choose **Update**.

## 3. Write your own skills

Each skill is a folder inside `skills/` with a `SKILL.md` file:

```text
skills/
  thank-you-note/
    SKILL.md        the instructions (required)
    tone-guide.md   extra text the helper can read (optional)
```

`SKILL.md` starts with a short header between `---` lines, then the instructions:

```markdown
---
name: thank-you-note
description: Use when someone wants to thank a person for a gift or a favour.
metadata:
  sovra-title: Write a thank-you note
  sovra-example: Help me thank my neighbour for watering my plants
---

Ask who the note is for, then write three to five warm sentences.
```

| Part | What to write |
| --- | --- |
| `name` | The folder's name, exactly. Lowercase letters and numbers joined by single hyphens, at most 32 characters, like `thank-you-note`. |
| `description` | When Sovra should use this skill, in one or two sentences. Sovra reads it to pick the right skill on its own. |
| `sovra-title` | Optional. The friendly name people see. Without it, the name is used with spaces. |
| `sovra-example` | Optional. Something a person might ask, in their own words. The **Skills** page shows it, and **Try the example** puts it in the chat. One line, at most 200 characters. |
| The instructions | Plain steps, as you would explain the job to a helpful person. |

To add a skill, copy the `thank-you-note` folder, rename the folder, and set
`name` to the new folder name. Delete the example when you don't need it.

Put the plugin's one-line description in `.claude-plugin/plugin.json`. Sovra shows it
under the plugin's name. The same layout also works as a Claude Code plugin.

### Limits

Sovra leaves out anything it can't use and tells you what it left out:

- Up to 32 skills. Each `SKILL.md` can be up to 64 KB.
- Text files next to a `SKILL.md` (guides, templates, examples) come with the
  skill: up to 64 files per skill, 128 KB each, and 1.5 MB in total. Pictures and
  other non-text files are left out.
- Folders that start with a dot (except `.claude`), and `node_modules`, `target`,
  `vendor` and `__pycache__`, are skipped.
- Written skill attachments remain text; `allowed-tools` grants no permissions.
- Only the files declared in `sovra-workspace.json` run inside the approved sandbox.
  It has no ordinary network, file-system or shell access.

## Build your own interactive skill

Open your copy in any code editor and describe the workspace you want. Coding assistants
that read `AGENTS.md` or `CLAUDE.md` are directed to the included
[responsive workspace skill](.agents/skills/responsive-workspace/SKILL.md). In another
editor, give your assistant that file explicitly. No editor plugin is required.
The [responsive guide](docs/responsive-workspaces.md) explains the shared layout,
keyboard, accessibility and fold-continuity rules, with primary sources.


Edit `workspace/index.html`, `workspace/app.js` and `workspace/styles.css`. Keep the
manifest's `title` and `description` readable: Sovra uses them for the skill card.
A verified workspace automatically registers a stable `/plugin-…-workspace`
shortcut and an **Open workspace** action. Do not add a pretend chat instruction
that tells the helper to open a URL; the installed skill opens the real sandbox.
Written skills can still sit alongside it in `skills/`.

The page uses `sovra.readState()` and `sovra.saveState(value, expectedRevision)`.
Saves live on the paired computer and are shared across its desktop and phone
views. A stale view cannot overwrite a newer save. Keep a person's draft on screen
when saving fails, show a clear error and let them reopen their last saved copy.
The computer must be running and phone access enabled for phone saves and tools.

Keep the same fields and draft when the window changes size or a phone folds.
The example preserves the active chart, notes or practice panel and keeps the
editing field visible with its text selection intact. Do not reload the page or
replace focused inputs just to adapt the layout.

After editing an asset, update its exact SHA-256 in `sovra-workspace.json`, for
example with `python3 tools/update-workspace.py` (or `--check` to verify without writing). Keep every asset local and declared.
Sovra verifies the files before installation and again before displaying them.
See the [workspace contract](https://github.com/Sovra-AI/SovraHarness/blob/main/docs/plugin-workspaces.md)
for limits and the bounded API. A plugin update asks for review and closes older
workspace sessions; it never silently deletes saved data.

## Suggest a connection (optional)

If your skills work best with an online service that speaks MCP, add a
`.mcp.json` file at the top of the repository:

```json
{
  "mcpServers": {
    "My notes service": { "url": "https://notes.example.com/mcp" }
  }
}
```

Sovra shows it under **What's included** with a **Set up connection** button. The
person still decides whether to connect. Only `https://` addresses are suggested;
servers that start a program on the computer are left out. Only add this for a
service you trust and that really exists.

## Check before you share

Every push runs the **Check plugin** workflow (the **Actions** tab). It runs
Sovra's own "Add from GitHub" rules on your repository and fails if anything
would be left out, so a green check means Sovra adds every skill.
It also runs the template's actual UI in a browser to check drafts, focus and
panel continuity through phone-sized fold and rotation changes in both themes.
It also checks full-width layout, 320–2560 CSS px, 200% text and saved notes in
Chrome and WebKit. Its screenshot gallery is available as a workflow artifact.
To run it locally (Python 3.10 or newer):

```sh
python3 -m venv .venv
.venv/bin/pip install playwright==1.58.0
.venv/bin/python -m playwright install chrome webkit
.venv/bin/python tests/test_continuity.py
.venv/bin/python tests/test_continuity.py --browser webkit
python3 tools/update-workspace.py --check
```

On Windows use `.venv\Scripts\python.exe` and `.venv\Scripts\pip.exe` instead.
Use `--screenshots /path/to/gallery` for a local gallery. Native presentation and
software keyboards still need the desktop and phone Development MCP checks described
in the guide; automated browser checks cannot guarantee arbitrary future edits on every device.

To run the same check on your computer, with [Rust](https://rustup.rs) installed:

```sh
git clone https://github.com/Sovra-AI/SovraHarness
cd SovraHarness
cargo run -p sovra-skills --example check_repository -- /path/to/your/repository your-name/my-writing-helpers
```

More detail: [Sovra's plugin guide](https://github.com/Sovra-AI/SovraHarness/blob/main/docs/plugins.md).

## Depend on another plugin

Use `sovra-dependencies.json` to declare your own version and pin each provider to
an exact reviewed version and commit. See the working
[trading plugin manifest](https://github.com/Sovra-AI/sovra-trading-plugin/blob/main/sovra-dependencies.json)
for the `name`, `repository`, `version`, `commit`, `network` and `tools` fields.
Call a declared provider using `sovra.callTool("name.tool", arguments)`.

Sovra downloads and verifies the complete dependency set before saving it, then
shows one combined permissions review. Cycles, missing packages and incompatible
installed versions stop installation without changing the library. Shared
dependencies are kept when a parent is removed and cannot be silently upgraded.
Keep network access in a bounded provider tool; never fetch directly from the UI.
The template itself needs no dependencies and works offline.
