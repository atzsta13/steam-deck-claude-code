# AGENTS.md

Instructions for AI coding agents (Claude Code, Codex, Gemini, Copilot, Cursor and others).

## What this repo is

A guide and small scripts for using the Claude Code CLI on a Steam Deck in SteamOS Desktop Mode without a physical keyboard. The user-facing steps are in `README.md`.

| File | Purpose |
|---|---|
| `config/keybindings.json` | Claude Code: Space = `voice:pushToTalk` |
| `tools/make-steam-layout.py` | Builds a Steam controller layout from Valve's template: R2 = Space, L2 = Meta+F11 / Meta+F12 |
| `tools/add-keyboard-row.py` | Copies the Plasma Keyboard layouts to the home folder and adds Esc, Tab and arrow keys |
| `bin/diktat` | Hold-to-talk wrapper for Speed of Sound (`diktat start` / `diktat stop`) |

## If a user asks you to set this up on their Steam Deck

1. Check the system first: `cat /etc/os-release`, `pacman -Q plasma-keyboard`, `claude --version`. Tested versions are in `README.md`.
2. Ask which parts they want: R2 voice, keyboard row, L2 dictation. They are independent, except that L2 also needs the controller layout.
3. Tell them that R2 and L2 stop being mouse buttons.
4. Back up before you replace anything. Merge into existing `~/.claude/keybindings.json` and `~/.claude/settings.json`; do not overwrite them.
5. The controller layout goes to `~/.local/share/Steam/steamapps/common/Steam Controller Configs/<account number>/config/413080/controller_neptune.vdf`. If there are several account folders, ask which one.
6. Steam must be fully closed while that file is replaced. Closing Steam can disable the Deck's controls in Desktop Mode, so ask first and make sure Steam gets started again.
7. The user probably has no keyboard. Run commands for them where you can and keep their typing to a minimum.

Do not use `sudo` or `steamos-readonly disable`. Nothing here needs them.

If `flatpak` fails with `bwrap: Creating new namespace failed: Function not implemented`, you are probably running inside a sandbox. Ask the user to approve that command outside the sandbox. Do not switch the sandbox off yourself.

## If you change this repo

- Python 3 standard library only. SteamOS has no `patch` command.
- Scripts must refuse to overwrite existing files and must stop if a template does not look as expected.
- Never commit generated `.vdf` files or copied keyboard layouts. Steam's saved layouts contain the user's Steam ID and account number.
- Mark anything that was not tested on a real Deck as untested.

Check your changes on a Steam Deck:

```bash
T=$(mktemp -d)
python3 tools/make-steam-layout.py "$T/layout.vdf"
python3 tools/add-keyboard-row.py --dest "$T/layouts"
bash -n bin/diktat
```
