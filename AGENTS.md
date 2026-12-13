# Working on this Sovra plugin

For workspace HTML, CSS, interactions or layout tests, read and apply
[responsive-workspace](.agents/skills/responsive-workspace/SKILL.md) and its linked guide.
Preserve the single responsive workspace across desktop, iOS, Android and folding phones.

Keep plugin-user skills in `skills/`; developer instructions belong in `.agents/skills/`.
After asset edits run `python3 tools/update-workspace.py` and `--check`, then the browser
test documented in README.md. Keep README and CHANGELOG aligned with user-facing changes.
Update `.claude-plugin/plugin.json` and `sovra-dependencies.json` versions together when
preparing a release. Do not add secrets, remote UI assets or direct network requests.
