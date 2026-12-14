<p align="center">
  <img src=".github/banner.svg" alt="mysthud, a clean white rayshud edit for Team Fortress 2" width="100%">
</p>

<p align="center">
  <a href="https://github.com/jiaweing/mysthud2/releases/latest/download/mysthud.zip"><img src="https://img.shields.io/badge/Download-mysthud-ffffff?style=for-the-badge&labelColor=161a20&color=f5f7fa" alt="Download mysthud"></a>
</p>

<p align="center">
  <a href="https://www.teamfortress.com/"><img src="https://img.shields.io/badge/Team%20Fortress%202-HUD-b8383b?style=flat-square" alt="Team Fortress 2 HUD"></a>
  <a href="https://github.com/raysfire/rayshud"><img src="https://img.shields.io/badge/based%20on-rayshud-5885a2?style=flat-square" alt="Based on rayshud"></a>
  <a href="https://github.com/jiaweing/mysthud2/releases/latest"><img src="https://img.shields.io/github/v/release/jiaweing/mysthud2?style=flat-square&label=version&color=2b3139" alt="Latest version"></a>
  <a href="https://github.com/jiaweing/mysthud2/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/jiaweing/mysthud2/ci.yml?branch=master&style=flat-square&label=checks&color=2b3139" alt="Checks"></a>
</p>

<p align="center">
  <a href="#features">Features</a> ·
  <a href="#install">Install</a> ·
  <a href="#options">Options</a> ·
  <a href="#colours">Colours</a> ·
  <a href="#credits">Credits</a>
</p>

<br>

mysthud is a clean white HUD for Team Fortress 2, built on [rayshud](https://github.com/raysfire/rayshud). It keeps rayshud's layout, swaps its cyan for white, and adds the best parts of other HUDs.

## Features

- **White theme.** rayshud's cyan becomes white, and HUD elements use pure white instead of TF2's dull white.
- **Drop-in options.** Switch an option on by moving one file. HUD files are never overwritten, so updates keep your setup.
- **Streamer mode.** Hides names, avatars and chat. Turn it on by renaming one folder.
- **Boss health and match timer.** Boss health bar and match timer gradient from ToonHUD.
- **Mann vs. Machine.** Cash box above the ammo with missed money under it, and a bigger, shadowed balance drawn above other HUD parts. A Done button behind the end of game screen gets you out of a black screen (the fix budhud uses).
- **Countdown.** The casual and competitive countdown number and its shadow move together.
- **Scoreboard.** Header and info window from the original mysthud.
- **Menu music.** Rock versions of four TF2 menu themes. Delete the `gamestartup` files in `sound/ui` for the stock music.

## Install

1. Download [`mysthud.zip`](https://github.com/jiaweing/mysthud2/releases/latest/download/mysthud.zip) from the [latest release](https://github.com/jiaweing/mysthud2/releases/latest).
2. Make a folder named `mysthud` in your TF2 `custom` folder and extract the zip into it.

   | System | Folder |
   |---|---|
   | Windows | `C:\Program Files (x86)\Steam\steamapps\common\Team Fortress 2\tf\custom` |
   | Linux | `~/.steam/steam/steamapps/common/Team Fortress 2/tf/custom` |

3. Restart your game.

> [!IMPORTANT]
> TF2 loads one HUD at a time. Remove any other HUD from `custom` first.

The version you have is in the bottom right corner of the main menu and in `version.txt`. Each [release](https://github.com/jiaweing/mysthud2/releases) lists what changed and the SHA256 of its zip.

<details>
<summary><b>Folder layout</b></summary>

```
tf
└── custom
    └── mysthud
        ├── #customizations
        ├── cfg
        ├── materials
        ├── resource
        ├── scripts
        ├── sound
        ├── info.vdf
        └── version.txt
```

</details>

<details>
<summary><b>Update</b></summary>

1. Copy your `#customizations/_enabled` folder somewhere safe.
2. Delete the `mysthud` folder from `tf/custom` and install the latest release.
3. Put your `_enabled` folder back and restart your game.

</details>

<details>
<summary><b>Uninstall</b></summary>

Delete the `mysthud` folder from `tf/custom` and restart your game.

</details>

## Options

Options live in `#customizations`. Move a file into `#customizations/_enabled` to turn it on, move it out to turn it off, then restart your game.

| Option | What it does | Default |
|---|---|:---:|
| `classselection-center` | Class selection menu in the middle of the screen | ✓ |
| `teammenu-center` | Team selection menu in the middle of the screen | ✓ |
| `hudplayerclass-left` | 3D player model in the bottom left corner | ✓ |
| `hudplayerclass-alternate` | 3D player model in rayshud's alternate spot | |
| `hudplayerhealth-cross` | Team coloured cross next to the health number | |
| `hudplayerhealth-broesel` | Health as a broesel style cross | |
| `huddamageaccount-overhealth` | Last damage number above your health | |
| `scoreboard-minimal` | Smaller scoreboard for 6v6 and Prolander | |
| `mainmenuoverride-classic` | rayshud's classic main menu | |
| `*-alternate` (three files) | rayshud's alternate game mode picker | |

> [!NOTE]
> Use one health style at a time, and enable the three `*-alternate` picker files together. To write your own option, see [`#customizations/readme.txt`](%23customizations/readme.txt).

### Streamer mode

Hides player names, avatars and chat so you can stream or record without showing who is in the match. Rename the folder `#customizations/_streamermode` to `streamermode` to turn it on, rename it back to turn it off. It wins over every other option.

## Colours

<p align="center">
  <img src=".github/colors.png" alt="mysthud colours: white health, green when overhealed, pink when hurt, white clip with blue reserve ammo, cyan damage numbers" width="100%">
</p>

Each colour is one line in [`resource/scheme/clientscheme_colors.res`](resource/scheme/clientscheme_colors.res), written as `red green blue alpha` (0 to 255). Edit, save, restart.

| Name in the file | Used for | Value |
|---|---|---|
| `Health Normal` | Health | `255 255 255 255` |
| `Health Buff` | Health when overhealed | `48 255 48 255` |
| `Health Hurt` | Health when low | `255 166 166 255` |
| `Ammo In Clip` | Ammo in the clip | `255 255 255 255` |
| `Ammo In Reserve` | Ammo in reserve | `0 191 255 255` |
| `Damage Numbers` | Damage you deal | `72 255 255 255` |

<details>
<summary><b>For maintainers</b></summary>

rayshud is the upstream. To pull its newest version:

```
tools/update-from-rayshud.sh
```

It merges rayshud, carries its changes into the `*-base.res` files and rebuilds the options with `tools/customizations.py` (Python 3.10+). It stops before the commit, so the result can be checked in game first. Then `tools/check.py` checks every file the way the game reads it: missing files, wrong upper or lower case in a file name (that only breaks on Linux and Steam Deck), options that change a control the layout does not have, fonts, file layout and the version number. The folders under `resource/ui/#customizations` are rayshud's own variants, kept only as the source for the options.

Releases come from the commit messages on `master`. Every push runs `tools/check.py` and builds the zip with `tools/build.py`. A commit named `fix: ...` raises the last number of the version, `feat: ...` the middle one, `feat!: ...` the first. [release-please](https://github.com/googleapis/release-please) keeps a pull request open with the next version and its changelog. Merging it tags `vX.Y.Z` and publishes the release with `mysthud.zip` and its SHA256. Screenshots in `.github/screenshots` are added to the release notes.

The logo and banner are SVGs in `.github`. The logo is Myst's Santa hat. The banner wordmark is set in Cerbetica, the HUD's own font.

</details>

## Credits

- [rayshud](https://github.com/raysfire/rayshud) by raysfire, maintained by CriticalFlaw, the base HUD
- [ToonHUD](http://toonhud.com/) for the boss health bar and match timer gradient
- budhud, flawhud and m0rehud as references for fixes
- [Friedrich Habetler Music](https://www.youtube.com/channel/UCxNHoPzGagd7YxvWavZj8Ag) for the rock menu themes
- [Mr. Light](https://www.youtube.com/watch?v=bhZ8JV2C79A) for the main menu background

<p align="center">
  <br>
  <img src=".github/logo.svg" alt="mysthud logo" width="48">
</p>
