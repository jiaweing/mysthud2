<p align="center">
  <img src=".github/banner.png" alt="mysthud, a clean white rayshud edit for Team Fortress 2" width="100%">
</p>

<p align="center">
  <a href="https://www.teamfortress.com/"><img src="https://img.shields.io/badge/Team%20Fortress%202-HUD-b8383b?style=flat-square" alt="Team Fortress 2 HUD"></a>
  <a href="https://github.com/raysfire/rayshud"><img src="https://img.shields.io/badge/based%20on-rayshud-5885a2?style=flat-square" alt="Based on rayshud"></a>
  <a href="https://github.com/jiaweing/mysthud2/commits/master"><img src="https://img.shields.io/github/last-commit/jiaweing/mysthud2?style=flat-square&label=updated" alt="Last update"></a>
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#options">Options</a> ·
  <a href="#colours">Colours</a> ·
  <a href="#what-differs-from-rayshud">What differs from rayshud</a> ·
  <a href="#credits">Credits</a>
</p>

<p align="center">
  <a href="https://github.com/jiaweing/mysthud2/archive/master.zip"><img src="https://img.shields.io/badge/Download-mysthud-2ea44f?style=for-the-badge" alt="Download mysthud"></a>
</p>

mysthud is a HUD for Team Fortress 2. It is myst's edit of [rayshud](https://github.com/raysfire/rayshud): the same layout, with a white theme instead of cyan, clean white HUD elements, and a few parts I liked better from other HUDs.

I like rayshud, so most of it is left alone. I only changed the parts that looked off to me.

## Install

1. [Download the HUD](https://github.com/jiaweing/mysthud2/archive/master.zip). You get `mysthud2-master.zip`.
2. Open your TF2 `custom` folder.

   | System | Folder |
   |---|---|
   | Windows | `C:\Program Files (x86)\Steam\steamapps\common\Team Fortress 2\tf\custom` |
   | Linux | `~/.steam/steam/steamapps/common/Team Fortress 2/tf/custom` |

3. Remove any other HUD from that folder. TF2 can only use one HUD at a time.
4. Extract the .zip into the `custom` folder. It should look like this.

   ```
   tf
   └── custom
       └── mysthud2-master
           ├── #customizations
           ├── cfg
           ├── materials
           ├── resource
           ├── scripts
           ├── sound
           └── info.vdf
   ```

5. Restart your game.

<details>
<summary><b>Update</b></summary>

1. Keep a copy of your `#customizations/_enabled` folder if you changed it.
2. Delete the HUD folder from `tf/custom`.
3. Download the HUD again and install it as above.
4. Put your `_enabled` folder back, then restart your game.

</details>

<details>
<summary><b>Uninstall</b></summary>

1. Delete the HUD folder from `tf/custom`.
2. Restart your game.

</details>

## Options

Options are small files in the `#customizations` folder. Move a file into `#customizations/_enabled` to switch it on, and move it back out to switch it off. Then restart your game. You never have to overwrite a HUD file.

| Option | What it does | Default |
|---|---|:---:|
| `classselection-center` | Class selection menu in the middle of the screen | on |
| `teammenu-center` | Team selection menu in the middle of the screen | on |
| `hudplayerclass-left` | 3D player model in the bottom left corner | on |
| `hudplayerclass-alternate` | 3D player model in rayshud's alternate spot | off |
| `hudplayerhealth-cross` | Team coloured cross next to the health number | off |
| `hudplayerhealth-broesel` | Health as a broesel style cross | off |
| `huddamageaccount-overhealth` | Last damage number above your health | off |
| `scoreboard-minimal` | Smaller scoreboard, good for 6v6 or Prolander | off |
| `mainmenuoverride-classic` | rayshud's classic main menu | off |
| `*-alternate` (three files) | rayshud's alternate game mode picker, enable all three together | off |

Use only one of the two health options at a time. The full list, and how to write your own option, is in [`#customizations/readme.txt`](%23customizations/readme.txt).

The old streamer mode is gone, because rayshud removed the files it was built on.

## Colours

<p align="center">
  <img src=".github/colors.png" alt="mysthud colours: white health, green when overhealed, pink when hurt, white clip with blue reserve ammo, cyan damage numbers" width="100%">
</p>

The picture shows the HUD's own font and colours. It is not an in-game screenshot.

Every colour is one line in [`resource/scheme/clientscheme_colors.res`](resource/scheme/clientscheme_colors.res), written as `red green blue alpha` from 0 to 255. Change the numbers, save, and restart your game.

| Name in the file | Used for | Value |
|---|---|---|
| `Health Normal` | Health number | `255 255 255 255` |
| `Health Buff` | Health when overhealed | `48 255 48 255` |
| `Health Hurt` | Health when low | `255 166 166 255` |
| `Ammo In Clip` | Ammo in the clip | `255 255 255 255` |
| `Ammo In Reserve` | Ammo in reserve | `0 191 255 255` |
| `Damage Numbers` | Damage you deal | `72 255 255 255` |

## What differs from rayshud

- **White theme.** rayshud's cyan is white here, and HUD elements use pure white instead of TF2's dull white.
- **Options as drop-in files.** You switch them on by moving one file, not by overwriting HUD files.
- **Boss health bar and match timer gradient** from ToonHUD.
- **Mann vs. Machine.** The cash box sits above the ammo with the missed money right under it. The balance is bigger, has a shadow and is drawn above other HUD parts. If the game ever leaves you on a black end of game screen, a Done button behind it gets you out (the same fix budhud uses).
- **Casual and competitive countdown.** The number and its shadow move together.
- **Scoreboard header and info window** from the older mysthud.
- **Main menu music.** Rock versions of four TF2 menu themes. Delete the `gamestartup` files in `sound/ui` to get the stock music back.

## For maintainers

rayshud is the upstream of this HUD. To pull its newest version, run this.

```
tools/update-from-rayshud.sh
```

The script merges rayshud, carries its changes into the `*-base.res` files, and rebuilds the options with `tools/customizations.py` (Python 3.10 or newer). It stops before the commit, so the result can be checked in game first. The folders under `resource/ui/#customizations` are rayshud's own copy-over variants. They stay in the repo only as the source for the options.

## Credits

**HUDs**

- [rayshud](https://github.com/raysfire/rayshud) by raysfire, maintained by CriticalFlaw (the original HUD)
- [ToonHUD](http://toonhud.com/) (boss health bar, match timer gradient)
- budhud, flawhud and m0rehud (reference for fixes)
- and a few other HUDs

**Others**

- [Friedrich Habetler Music](https://www.youtube.com/channel/UCxNHoPzGagd7YxvWavZj8Ag) (main menu themes, rock version)
- [Mr. Light](https://www.youtube.com/watch?v=bhZ8JV2C79A) (main menu background)
