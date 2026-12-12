# Start here — one skill, one folder

1. Extract this ZIP. The inner folder named `builder-profile` is the skill; do not copy only SKILL.md.
2. Completely close Codex. Your confirmed existing Windows installation is `C:\Users\trupe\.codex\skills\builder-profile`. Move that entire old folder to a backup outside all skill directories (e.g. Documents/Builder-Profile-v0.2-backup). Keep it recoverable; do not merge folders. Copy the new whole `builder-profile` folder into the same existing recognized skills directory. Do not add a second copy in `.agents/skills` or the project. If your active path has changed, use your actual discovered path instead. If copying fails, restore the backup; do not bypass permissions.
3. Reopen Codex, start a fresh chat, and ask once: `Confirm the active builder-profile path and that the core says Personal Edition v0.3. Do not edit anything.` Then use `$builder-profile` and describe your real project. No new benchmark is required.

Other tools: see docs/INSTALL.md for tool-specific locations and adapters; use a separate backup before any replacement. Existing installer is also available for supported destinations. Use `python scripts/budget.py` and `python -m unittest discover -s tests` if you choose to validate locally, not as a daily task.

Use it for new project: `Use $builder-profile. I want to build [product]. Understand its users, propose an appropriate direction and proceed within approved scope.`

Use it for existing project: `Use $builder-profile. Improve [area]. Inspect my current project first, preserve unrelated design and behavior, verify the actual result.`

The exact prior installed v0.2 pack was not provided; this standalone pack reconstructs the reported v0.2 improvements on the supplied original base. Keep the v0.2 backup in case of any issue. See CHANGELOG.md and docs/VALIDATION.md.
