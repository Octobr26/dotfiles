---
name: poteto-mode
description: Run the vendored pstack workflow in Codex CLI for a substantive investigation, implementation, verification, or a named pstack skill.
---

# Poteto mode for Codex CLI

Resolve this SKILL.md to its physical path. From its directory, the pinned [upstream skill catalog](../../upstream/skills/) is two levels up under `upstream/skills/`. Work in the user's target repository.

If the user names a specific pstack skill such as `correct` or `create-verification-skill`, read its upstream SKILL.md and follow it. Otherwise read [poteto-mode](../../upstream/skills/poteto-mode/SKILL.md), then the playbook and leaf skills it selects. Resolve sibling references inside the pinned catalog.

## Running the playbooks in Codex

- Use the current Codex model and effort. For authorized delegation, use the available Codex agent tools and pass the upstream mode and worker file paths to the worker. If independent review is required and unavailable, report that gap.
- Use the shell and existing project commands for CLI checks. For UI checks use the project's verification skill, Playwright setup, or available browser tools. Exercise the user action and inspect the result. Report any unavailable Cursor-only step and the check actually run.
- When asked to generate a project verification skill, write it under `.agents/skills/verify-<app>/` and use upstream's bundled references. Leave Cursor-specific model setup to the user's Codex settings.
- Apply the user's scope, repository instructions, branch and PR-state decisions throughout. Shipping playbooks operate within the user's authorization for commits, pushes, PRs and merges. A read-only investigation ends with its findings.
