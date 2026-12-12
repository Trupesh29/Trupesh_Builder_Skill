# Installation and Usage

The pack is one folder (`builder-profile/`) built on the open Agent Skills format: a `SKILL.md` with `name` and `description`, plus optional `references/` and `scripts/`. Claude Code, Codex and Antigravity read this format. Folder locations below come from each tool's documentation as of December 2026; confirm against the current docs if a tool has changed.

## Requirements
- Python 3.10 or newer (standard library only) for `verify.py`, tests and the installer. Without Python the skill still works; only the scan script is unavailable.

## Fastest path (any tool)
```
python scripts/install.py --target claude-user          # personal, all projects
python scripts/install.py --target claude-project --project PATH   # one repo
python scripts/install.py --target path --dest ./somewhere --dry-run
```
The installer stages and validates a copy before cutover. `--force` backs up the existing pack outside the skills directory before replacing it. Close the AI application before replacement. For your existing Codex path use START_HERE.md.

## Claude Code
| Scope | Location |
|---|---|
| Personal (all projects) | `~/.claude/skills/builder-profile/` |
| One project (commit it) | `<project>/.claude/skills/builder-profile/` |

Windows PowerShell:
```
Copy-Item -Recurse .\builder-profile "$HOME\.claude\skills\builder-profile"
```
macOS or Linux:
```
cp -r builder-profile ~/.claude/skills/builder-profile
```
Claude Code watches skill folders, so edits to an existing skills directory usually apply in the current session. If you created the top-level skills directory for the first time, restart Claude Code once.

**Check it works**
1. Ask "What skills are available?" and confirm `builder-profile` is listed.
2. Give a small task ("change this button label"). It should proceed without a contract or approval request.
3. Give a large task ("redesign the dashboard and switch the database"). It should state an intent contract and wait for approval.
4. You can also invoke it directly with `/builder-profile`.

The skill's description tells Claude when to load it. If it does not trigger on your kind of task, edit the `description` line in `SKILL.md`, not the body.

## Codex
| Scope | Location |
|---|---|
| Personal | `~/.agents/skills/builder-profile/` |
| One repo | `<repo>/.agents/skills/builder-profile/` |

On this user’s computer, `.codex/skills/builder-profile` is the confirmed working path. The installer retains that path if it is the only existing user copy. If both user locations exist, it stops rather than creating duplicate discovery. Other project-specific copies must be checked separately. Codex also reads `AGENTS.md`. If you prefer a single always-visible file, run `python scripts/install.py --target agents-md --project <repo>` and add the printed block (also in `adapters/AGENTS.md`) to your `AGENTS.md`. Keep the pack in `.builder-profile/` so the references stay on demand.

## Antigravity
| Scope | Location |
|---|---|
| Workspace | `<project>/.agent/skills/builder-profile/` |
| Global | `~/.gemini/antigravity/skills/builder-profile/` |

If your Antigravity version does not load skills, use the `AGENTS.md` route above or paste the compact core into its rules.

## ChatGPT
ChatGPT now supports skills built on the same format, and you can build them outside ChatGPT and upload them; follow the current Help Center steps for your plan. If skills are unavailable on your plan:
1. Paste `adapters/chatgpt-instructions.md` into Project instructions.
2. Upload the relevant files in `references/` and its subdirectories as Project files.
3. Scripts usually cannot run in chat. Use the manual checks in `references/quality-gates.md`, or run `verify.py` yourself and paste the output.

## Adapting to any other tool
Keep `SKILL.md` (under 800 estimated tokens) always visible and the `references/` files on demand. If a tool has no progressive loading, include only the references relevant to the current task. Regenerate adapters after editing `SKILL.md`: `python scripts/build_adapters.py`.

## Using the scanner
```
python scripts/verify.py scan <project>                 # existing project, advisory strictness
python scripts/verify.py scan <project> --mode new      # new project, defaults enforced
python scripts/verify.py scan <project> --format json   # for logs and the evaluation
python scripts/verify.py report REPORT.md --size M --ui # lint a completion report
```
Errors must be fixed or suppressed with a reason. Warnings must be fixed or explained. Info is a signal. A clean scan is not proof of correctness. Per-project settings go in `.builder-profile.json` (see `.builder-profile.example.json`). Suppress one finding inline: `// builder-profile: allow random-data -- reason`.

## Maintaining the pack
- After editing `SKILL.md` or references, run `python -m unittest discover -s tests -v`. Tests enforce the token budget, frontmatter, reference links, adapter sync and the register's verification columns.
- When you verify an unverified finding (U items), update `references/findings-register.md`: move it to verified or remove it.
- Keep `SKILL.md` small. If a rule matters only for one kind of task, it belongs in a reference.
