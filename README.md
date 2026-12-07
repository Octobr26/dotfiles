# dotfiles

Personal shell and terminal setup.

## Includes

- `zsh_stuff`
- `AGENTS.md`
- `CLAUDE.md`
- `config/agents/AGENTS.md`
- `config/agents/workflows/`
- `config/claude/agents/`
- `config/skills/`
- `.ignore`
- `config/nvim`
- `config/atuin`
- `config/starship/starship.toml`
- `config/git/ignore`
- `config/herdr/config.toml`
- `config/ghostty/config.ghostty`
- `config/lazygit/config.yml`
- `scripts/remote_run`
- `install.sh`
- `setup`
- `setup-luis`
- OS package hints under `os/`

## AI Agent Notes

Repo `AGENTS.md` is the shared map for agents working inside this dotfiles checkout. `CLAUDE.md` exists only as Claude's repo entry point and points back to `AGENTS.md`, so repo guidance stays in one place.

`config/agents/AGENTS.md` is the global high-level agent instruction source for Luis' computer. The installer links it to `~/AGENTS.md`, then links `~/CLAUDE.md`, `~/.codex/AGENTS.md`, and `~/.claude/CLAUDE.md` back to `~/AGENTS.md`.

`config/agents/workflows/` contains the portable routing layer for non-trivial work outside a project with its own workflow. It supports local, remote, and cloud execution without coupling task coordination to a specific agent UI or provider.
Its research route separates evidence collection, synthesis, and local pattern-fit before a proposed change is planned.
Its challenge route uses bounded, evidence-driven skepticism and adjudication for material assumptions and results.

`config/claude/agents/` provides user-level Claude Code subagents with explicit model selection and supported effort settings for the universal workflow. The installer links each definition into `~/.claude/agents/` without taking ownership of unrelated personal subagents.
It also moves legacy agent symlinks owned by this checkout into the install backup directory.

The three agent-related source directories have separate jobs:

| Edit here | Purpose | Installed entry points |
| --- | --- | --- |
| `config/agents/` | Shared instructions, workflows, and their supporting scripts | `~/.codex/AGENTS.md` and `~/.claude/CLAUDE.md` reach the same global source |
| `config/skills/` | Shared reusable skills, including local adaptations and pinned imports | `~/.agents/skills/<name>` for Codex and `~/.claude/skills/<name>` for Claude |
| `config/claude/agents/` | Claude-specific subagent definitions | `~/.claude/agents/<name>.md` |

The installer links each shared skill to one canonical source in this checkout.
Every directory under `config/skills/` containing `SKILL.md` is installed, so adding a skill needs no second name list.
It migrates only its own legacy `~/.codex/skills/` links, backs up the retired links, and preserves conflicting personal installations.
The native directories also contain provider state, bundled skills, plugins, and CLI-installed skills; those retain their existing owners.
Universal workflows load them only when relevant; handoff remains explicitly requested.
See [the catalog](config/skills/README.md) for sources and updates, and [the integration plan](docs/agent-skills-plan.md) for routing and verification.

Run `skill-usage --installed --days 30` for observed use across installed standalone personal skills.
Add `--json` to see each installation path and its resolved source.
The default `skill-usage --days 30` remains scoped to the imported Matt Pocock collection.
An installation shows what is present; transcript observations show recorded calls or reads, with shell path mentions reported separately.
Zero observations means not observed, not unused; this report does not measure enabled plugins, active hooks, or successful application.

To refresh only skills from a clean checkout of `main`, without package updates:

```sh
git pull --ff-only
bash -c 'source ./install.sh; link_workflow_skills'
skill-usage --check-installation
```

The installation check is read-only and exits nonzero for missing, changed, or legacy managed installations.
Add `--json` for per-skill hashes; compare `source_digest` across machines at the same clean revision to check that maintained skill contents match.
CLI-installed skills such as `rex` and `no-mistakes` are listed separately and remain owned by those tools.

`conventional-commits` preserves the ticket-first rule for `gitkraken.dev` and follows each other repository's own convention before its fallback.
`write-today` keeps its reusable procedure here; personal Notion destinations, checkout paths and scheduling details belong under `~/.config/agent-context/write-today/`.
Transfer that private context separately when setting up another machine, or establish the intended destination in the session before saving a work log.

### Poteto trial branch

On the `poteto-harness` branch, use [the Poteto activation and rollback instructions](workflows/pstack/README.md) to switch Codex on one Mac without running general setup.

## Install

```sh
git clone https://github.com/Octobr26/dotfiles.git ~/dev/dotfiles
cd ~/dev/dotfiles
./setup
```

Use `./setup` for general/shared machines. Use `./setup-luis` for Luis' personal setup.

The installer detects `macos`, `linux`, `wsl`, or `windows`.

- first, it runs `git pull --ff-only` in the dotfiles repo so setup uses the latest checkout when possible
- prints a before/after tool check with installed paths and versions
- installs packages automatically unless `DOTFILES_SKIP_PACKAGES=1` is set
- `./setup` prompts before installing optional tools: Codex, Claude, and `spotify_player`
- `./setup-luis` installs those optional tools without prompting
- updates existing supported tools by default; set `DOTFILES_UPDATE_TOOLS=0` to only install missing Linux release/script tools
- macOS uses `brew bundle`; when `NVM_DIR` is set (nvm machines) the installer skips the Brewfile's `node` so Homebrew Node does not shadow nvm
- Linux/WSL uses `apt-get`, `dnf`, or `yum`; this covers Amazon Linux on EC2 through `dnf`/`yum`
- Linux installs or updates Neovim from the official release archive under `~/.local/opt`, avoiding older distro packages
- Amazon Linux enables an EC2 compatibility path: it checks for low disk or inode headroom, cleans package caches and old journal entries when needed, installs current Rust/Cargo through `rustup`, installs a pinned Zig release into `~/.local/bin`, builds `tree-sitter-cli` locally into `~/.local/bin`, and points Mason's `tree-sitter` shim at that local binary to avoid glibc-mismatched prebuilt releases
- Amazon Linux also writes managed `~/.bashrc` and `~/.inputrc` blocks so default EC2 bash sessions see `~/.local/bin`, Up/Down history, Mac Delete/backspace, and forward-delete escape sequences
- Neovim config prefers Zig for Treesitter parser builds by setting `CC="zig cc"` and `CXX="zig c++"` when `zig` is available
- Linux installs or updates ripgrep (`rg`) and fd from official release archives when distro packages are missing or stale
- Linux also installs or updates lazygit, starship, zoxide, and Atuin through upstream install scripts/releases when packages are not available
- Mutagen installs through Homebrew on macOS or from its official release archive on Linux/WSL
- pnpm installs/updates through npm into `$HOME/.local`; when `NVM_DIR` is set the installer leaves the npm prefix alone so nvm keeps working
- Codex installs/updates through Homebrew on macOS, and through npm into `$HOME/.local` on other platforms, only when selected
- Claude CLI installs/updates through npm into `$HOME/.local` only when selected
- `spotify_player` installs through Homebrew on macOS when available, or through Cargo on Linux/WSL
- pnpm defaults to `pnpm@10` to avoid `pnpm@11` requiring Node `>=22.13`; override with `DOTFILES_PNPM_SPEC=pnpm@latest`
- Rust installs through `rustup` on Linux so Amazon Linux does not use its older repo `rustc`; the default minimum is `1.74.1`, override with `DOTFILES_RUST_MIN_VERSION`
- `tree-sitter-cli` defaults to `0.22.6`; override with `DOTFILES_TREE_SITTER_CLI_VERSION` or `DOTFILES_TREE_SITTER_CLI_VERSIONS`
- Zig defaults to `0.13.0` for Amazon Linux compatibility; override with `DOTFILES_ZIG_VERSION`
- after package work, it reports any remaining Homebrew, Linux package-manager, or npm global updates it can see
- links `.ignore` to `~/.ignore`
- links global agent instructions through `~/AGENTS.md` for Codex and Claude entrypoints
- links the universal Claude workflow agents individually under `~/.claude/agents/`
- macOS/Linux/WSL: links the Herdr config at `~/.config/herdr/config.toml`
- macOS: links Ghostty and lazygit from their `~/Library/Application Support/...` locations
- Linux/WSL: links Ghostty and lazygit under `~/.config/...`
- zsh setup is automatic: `install.sh` adds a managed block to `~/.zshrc`
- that block adds this repo's `scripts/` folder to PATH and sources `zsh_stuff`
- Existing files are moved to `~/.dotfiles-backup/<timestamp>/`
- If symlinks are unavailable, the installer copies files instead

## zsh

This repo does not own `~/.zshrc`. The installer adds this managed block:

```zsh
export PATH="/path/to/dotfiles/scripts:$PATH"
source "/path/to/dotfiles/zsh_stuff"
```

`zsh_stuff` also keeps `scripts/` and `$HOME/.local/bin` in PATH when sourced directly.

## Theme

Run `theme` to choose from eight shared palettes for Ghostty, Herdr, Neovim, Starship, Atuin, bat, Spotify, Codex, and Claude: Catppuccin Mocha/Latte, Gruvbox Dark/Light, Dracula, Nord, and Solarized Dark/Light.
Lazygit uses terminal colors, and fzf explicitly selects its `base16` palette.
See [the selector guide](docs/theme-selector.md) for the Herdr popup, first-use steps, refresh behavior, and recovery.

## Remote Commands

`msync` safely creates a one-way synchronization session from the current local Git repository to the matching project directory on an SSH host.
`rfr` executes a remote command after flushing that session, while `rr` skips only the explicit flush.

Defaults:

```sh
REMOTE_RUN_SSH_HOST=dev
REMOTE_RUN_PROJECTS_DIR=/home/ec2-user/dev/projects
```

Override either variable in private shell configuration when a machine uses a different SSH alias or remote project root.
Clone the same repository locally and remotely, check out the same commit, and run this from anywhere inside the local repository:

```sh
msync
```

```sh
rfr si resources/TableExport-Tabs/events/exclude-entity.json -b
rr pytest resources/Controls/tests/test_controls.py -v
```

See `docs/mutagen-remote-workflow.md` for the safety checks, endpoint mapping, and macOS setup.

## Current local links

```sh
~/.ignore -> ~/dev/dotfiles/.ignore
~/AGENTS.md -> ~/dev/dotfiles/config/agents/AGENTS.md
~/CLAUDE.md -> ~/AGENTS.md
~/.codex/AGENTS.md -> ~/AGENTS.md
~/.claude/CLAUDE.md -> ~/AGENTS.md
~/.claude/agents/workflow-collector.md -> ~/dev/dotfiles/config/claude/agents/workflow-collector.md
~/.claude/agents/workflow-maker.md -> ~/dev/dotfiles/config/claude/agents/workflow-maker.md
~/.claude/agents/workflow-skeptic.md -> ~/dev/dotfiles/config/claude/agents/workflow-skeptic.md
~/.claude/agents/workflow-adjudicator.md -> ~/dev/dotfiles/config/claude/agents/workflow-adjudicator.md
~/.claude/agents/workflow-deep-agent.md -> ~/dev/dotfiles/config/claude/agents/workflow-deep-agent.md
~/.config/herdr/config.toml -> ~/dev/dotfiles/config/herdr/config.toml
~/.config/nvim -> ~/dev/dotfiles/config/nvim
~/.config/atuin -> ~/dev/dotfiles/config/atuin
~/.config/git/ignore -> ~/dev/dotfiles/config/git/ignore
~/.config/starship.toml -> ~/dev/dotfiles/config/starship/starship.toml
~/Library/Application Support/com.mitchellh.ghostty/config.ghostty -> ~/dev/dotfiles/config/ghostty/config.ghostty
~/Library/Application Support/lazygit/config.yml -> ~/dev/dotfiles/config/lazygit/config.yml
```

## Not Synced

- lazygit `state.yml`, because it stores recent repos, PRs, and command history
- Atuin history database, keys, and session files
- spotify-player cache, logs, and auth credentials
- GitHub auth and global `.gitconfig`

## Packages

macOS:

```sh
brew bundle --file ~/dev/dotfiles/os/macos/Brewfile
```

Linux/WSL:

```sh
cat ~/dev/dotfiles/os/linux/apt-packages.txt
cat ~/dev/dotfiles/os/linux/dnf-packages.txt
```

Windows:

```powershell
Get-Content ~/dev/dotfiles/os/windows/winget-packages.txt
```

For the closest Windows setup, install WSL and run `install.sh` inside WSL.
