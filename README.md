<div align="center">

<a href="https://github.com/Sovra-AI/SovraHarness"><img src="https://raw.githubusercontent.com/Sovra-AI/SovraHarness/main/crates/sovra-ui/assets/branding/sovra-logo.svg" alt="Sovra logo" width="72"></a>

<h1>Sovra plugin template</h1>

<p><strong>Teach Sovra a new skill by writing it down.<br>Copy this repository, change the words, and add it to Sovra with one paste.</strong></p>

<p>
  <a href="https://github.com/Sovra-AI/sovra-plugin-template/generate"><img alt="Use this template" src="https://img.shields.io/badge/Use%20this%20template-2ea44f?logo=github&logoColor=white"></a>
  <a href="https://github.com/Sovra-AI/sovra-plugin-template/actions/workflows/check.yml"><img alt="Check plugin" src="https://github.com/Sovra-AI/sovra-plugin-template/actions/workflows/check.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-blue"></a>
</p>

<p>
  <a href="#1-make-your-copy">Make your copy</a> ·
  <a href="#2-add-it-to-sovra">Add it to Sovra</a> ·
  <a href="#3-write-your-own-skills">Write a skill</a> ·
  <a href="#check-before-you-share">Check it</a> ·
  <a href="https://github.com/Sovra-AI/SovraHarness/blob/main/docs/plugins.md">Plugin guide</a>
</p>

<img src=".github/readme/add-from-github.png" alt="Sovra's Plugins page with this repository's address pasted into Add from GitHub" width="860">

</div>

A plugin gives [Sovra](https://github.com/Sovra-AI/SovraHarness) new skills: written
instructions that tell a helper how to do a job, like writing a thank-you note. No code is
needed, and nothing in a plugin is run on anyone's computer. This template already works,
and your copy is yours: keep the [MIT License](LICENSE) or choose another one.

<table>
  <tr>
    <td width="33%" valign="top"><b>1. Make your copy</b><br>Press <b>Use this template</b> and create a public repository.</td>
    <td width="33%" valign="top"><b>2. Add it to Sovra</b><br>Paste the repository's address into <b>Plugins → Add from GitHub</b> and turn it on.</td>
    <td width="33%" valign="top"><b>3. Write your skills</b><br>Each skill is one folder with a <code>SKILL.md</code> file in plain words.</td>
  </tr>
</table>

## 1. Make your copy

1. Choose [**Use this template**](https://github.com/Sovra-AI/sovra-plugin-template/generate) → **Create a new repository**.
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

Now ask Sovra something like *“Help me thank my neighbour for watering my plants”* and it
uses the thank-you skill. Your skill also appears on the **Skills** page under
**From plugins**.

When you change your repository later, choose **Check for update** in Sovra. It shows what
changed, and nothing changes until you choose **Update**.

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

<table>
  <tr><th align="left">Part</th><th align="left">What to write</th></tr>
  <tr><td><code>name</code></td><td>The folder's name, exactly. Lowercase letters and numbers joined by single hyphens, at most 32 characters, like <code>thank-you-note</code>.</td></tr>
  <tr><td><code>description</code></td><td>When Sovra should use this skill, in one or two sentences. Sovra reads it to pick the right skill on its own.</td></tr>
  <tr><td><code>sovra-title</code></td><td>Optional. The friendly name people see. Without it, the name is used with spaces.</td></tr>
  <tr><td><code>sovra-example</code></td><td>Optional. Something a person might ask, in their own words. The <b>Skills</b> page shows it, and <b>Try the example</b> puts it in the chat. One line, at most 200 characters.</td></tr>
  <tr><td>The instructions</td><td>Plain steps, as you would explain the job to a helpful person.</td></tr>
</table>

To add a skill, copy the [`thank-you-note`](skills/thank-you-note) folder, rename the folder,
and set `name` to the new folder name. Delete the example when you don't need it.

Put the plugin's one-line description in [`.claude-plugin/plugin.json`](.claude-plugin/plugin.json).
Sovra shows it under the plugin's name. The same layout also works as a Claude Code plugin.

<details>
<summary><b>Limits</b></summary>

Sovra leaves out anything it can't use and tells you what it left out:

- Up to 32 skills. Each `SKILL.md` can be up to 64 KB.
- Text files next to a `SKILL.md` (guides, templates, examples) come with the
  skill: up to 64 files per skill, 128 KB each, and 1.5 MB in total. Pictures and
  other non-text files are left out.
- Folders that start with a dot (except `.claude`), and `node_modules`, `target`,
  `vendor` and `__pycache__`, are skipped.
- Nothing in the repository is run. Scripts are kept as text only, and
  `allowed-tools` does not give a skill any tools.

</details>

<details>
<summary><b>Suggest a connection (optional)</b></summary>

If your skills work best with an online service that speaks MCP, add a `.mcp.json` file at
the top of the repository:

```json
{
  "mcpServers": {
    "My notes service": { "url": "https://notes.example.com/mcp" }
  }
}
```

Sovra shows it under **What's included** with a **Set up connection** button. The person
still decides whether to connect. Only `https://` addresses are suggested; servers that
start a program on the computer are left out. Only add this for a service you trust and
that really exists.

</details>

## Check before you share

Every push runs the **Check plugin** workflow (the **Actions** tab). It runs Sovra's own
“Add from GitHub” rules on your repository and fails if anything would be left out, so a
green check means Sovra adds every skill.

<details>
<summary><b>Run the same check on your computer</b></summary>

With [Rust](https://rustup.rs) installed:

```sh
git clone https://github.com/Sovra-AI/SovraHarness
cd SovraHarness
cargo run -p sovra-skills --example check_repository -- /path/to/your/repository your-name/my-writing-helpers
```

</details>

More detail: [Sovra's plugin guide](https://github.com/Sovra-AI/SovraHarness/blob/main/docs/plugins.md).
