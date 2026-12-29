# Claude Code on the Steam Deck: voice input and a better on-screen keyboard

How to use the Claude Code CLI on a Steam Deck in SteamOS Desktop Mode (KDE Plasma) without a physical keyboard, using only the Deck's own controls:

- **Hold R2** to talk to Claude Code. Let go and the prompt is sent.
- **Hold L2** to dictate into any other program (optional).
- **On-screen keyboard with Esc, Tab and arrow keys**, which opens when you tap a text field.
- **D-pad** = arrow keys, **A** = Enter, **B** = Escape, **X** = Steam keyboard (Valve's defaults).

Set up on SteamOS 3.9.8, Plasma Keyboard 6.7.3 and Claude Code 2.1.358. Other versions may differ.
Everything lives in the home folder: no root, no `steamos-readonly disable`.

AI agents: setup instructions for you are in [`AGENTS.md`](AGENTS.md).

## Problems this solves

- The Steam Deck on-screen keyboard is awkward for a terminal: Esc, Tab and arrow keys are missing or hard to reach.
- Claude Code menus need arrow keys, Enter and Esc.
- Claude Code voice input needs a key you can *hold*, which is hard on a touch keyboard.

## Get the files

```bash
git clone https://github.com/atzsta13/steam-deck-claude-code.git
cd steam-deck-claude-code
```

Or open Claude Code in this folder and ask: "Set this up on my Steam Deck."

## 1. Hold R2 to talk to Claude Code

Claude Code's push-to-talk is bound to Space, and R2 sends Space.

1. Copy [`config/keybindings.json`](config/keybindings.json) to `~/.claude/keybindings.json`. If you already have one, merge the `space` line.
2. Merge this into `~/.claude/settings.json`:

   ```json
   {
     "voiceEnabled": true,
     "voice": { "enabled": true, "mode": "hold", "autoSubmit": true }
   }
   ```

   `autoSubmit` sends the prompt when you release the trigger.
3. Set R2 to Space. Either do it by hand in Steam's controller settings for the Desktop Layout, or build the whole layout:

   ```bash
   python3 tools/make-steam-layout.py controller_neptune.vdf
   ```

   Quit Steam completely, back up the existing file, then put the new one here:

   ```
   ~/.local/share/Steam/steamapps/common/Steam Controller Configs/<your account number>/config/413080/controller_neptune.vdf
   ```

   Start Steam again. It only reads the file at startup.

**What you give up:** R2 and L2 are no longer mouse buttons. Click with the right trackpad or the touchscreen. A left trackpad click is now a right click.

## 2. On-screen keyboard with Esc, Tab and arrow keys

SteamOS ships KDE's Plasma Keyboard. This copies its layouts to your home folder and adds one row on top:

```bash
python3 tools/add-keyboard-row.py                  # fallback and German
python3 tools/add-keyboard-row.py fallback fr_FR   # or choose languages
```

Languages are the folder names in `/usr/share/plasma/keyboard/layouts`.
Then choose **Plasma Keyboard** under System Settings > Keyboard > Virtual Keyboard, and log out and back in.

- To undo it, remove `~/.local/share/plasma/keyboard/layouts`.
- The copy does not follow SteamOS updates. If the keyboard breaks after an update, remove the copy and run the script again.

## 3. Optional: hold L2 to dictate anywhere

This uses [Speed of Sound](https://flathub.org/apps/io.speedofsound.SpeedOfSound), which can only *toggle* recording. [`bin/diktat`](bin/diktat) turns that into hold-to-talk.

1. `flatpak install --user flathub io.speedofsound.SpeedOfSound`, then start it and set up a speech model. It has to be running for L2 to work.
2. Copy `bin/diktat` to `~/.local/bin/diktat` and make it executable.
3. In System Settings > Shortcuts, add two commands, using the full path:
   - `/home/deck/.local/bin/diktat start` on **Meta+F11**
   - `/home/deck/.local/bin/diktat stop` on **Meta+F12**
4. Use the layout from step 1. L2 sends Meta+F11 when pressed and Meta+F12 when released.

The script assumes a recording limit of 30 seconds. Change `MAX` if your model has a different one.

## Troubleshooting

### R2, L2, the D-pad and A suddenly do nothing useful

You are probably in the gamepad action set. Hold the ☰ button to switch back.

### The Steam controller layout did not change

Steam was still running when you replaced the file. Quit it fully, copy again, start it.

### An AI agent says it cannot run Flatpak apps because it is in a sandbox

```
bwrap: Creating new namespace failed: Function not implemented
```

Seen with Google Antigravity 2.42.0: its terminal sandbox was on, and Flatpak could not create its own sandbox inside it. Network access was blocked in the same way (`gh`: `error connecting to github.com`). You can approve a single command to run outside the sandbox, or turn off the terminal sandbox in the settings. Turning it off lets the agent run commands with all your user rights, so keep command approval on.

## License

MIT. The scripts read Valve's and KDE's files from your own device, so none of those files are included here.
