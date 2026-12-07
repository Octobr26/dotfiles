# Poteto harness for Codex CLI in Rex

On the Mac where you want to switch, run this from the `poteto-harness` branch:

```sh
./scripts/activate-poteto-codex
```

Start a fresh Codex session. Substantive tasks default to the Poteto workflow, or you can invoke `$poteto-mode` directly. Quick questions stay lightweight. Project instructions still apply.

Activation backs up replaced Codex instructions, the previous Poteto link, any user-level Jev skill in Codex's search paths, and any changed settings. It removes only the dotfiles readiness hook entries from Codex's hooks file, not project or unrelated hooks. It disables automatic Jev enrichment if enabled, without deleting its history. It does not run the general dotfiles installer or change dependencies. Claude's dedicated config and skills are untouched, but a shared Jev skill is no longer in the shared discovery folder after activation.

To roll back, follow the restore command printed by the activation script. Switching Git branches alone does not restore user config.

## Source

The `upstream/` folder is Lauren Tan’s pstack at [cursor/plugins commit a19705b](https://github.com/cursor/plugins/tree/a19705b938adff9da71d626b13e8c7901370f8ef/pstack), under its MIT license. The pinned tree is `defc4895e1ba72b7192d051a9560ee9d0c6ad363`. Codex-specific adaptations live in `codex/`.
