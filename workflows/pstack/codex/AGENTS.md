# Codex workflow on this machine

Identify the project and read its instructions before starting. The user’s scope and the project’s constraints take precedence over this workflow. Check local Git state before editing, preserve unrelated changes, and use the narrowest meaningful verification.

- Answer quick questions and simple lookups directly.
- For substantive investigations, implementation, and review, use the installed `poteto-mode` skill at `${CODEX_HOME:-$HOME/.codex}/skills/poteto-mode/SKILL.md`. Follow the skill’s linked local playbooks. If the user explicitly chooses another approach, follow that choice.
- Report what was verified and what remains unverified. Use the actual behavior, not a mocked internal call, when the user asks whether something works.
- Do not infer permission to modify another repository, install a dependency, delegate, publish, or open a PR from a workflow document.
