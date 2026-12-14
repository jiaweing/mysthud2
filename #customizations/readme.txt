mysthud options
===============

To switch an option ON : move its .res file from this folder into the "_enabled" folder.
To switch an option OFF: move it back out of "_enabled".
Then restart the game.

Nothing in resource/ui has to be copied or overwritten, so an update never wipes your choice
as long as you keep your "_enabled" folder.

On by default (already in "_enabled")
-------------------------------------
classselection-center.res     Class selection menu in the middle of the screen.
teammenu-center.res           Team selection menu in the middle of the screen.
hudplayerclass-left.res       3D player model in the bottom left corner.

Available (in this folder)
--------------------------
hudplayerclass-alternate.res      3D player model in rayshud's alternate spot.
hudplayerhealth-cross.res         Team coloured cross next to the health number.
hudplayerhealth-broesel.res       Health as a broesel style cross.
huddamageaccount-overhealth.res   Last damage number above your health.
scoreboard-minimal.res            Smaller scoreboard, good for 6v6 or Prolander.
mainmenuoverride-classic.res      rayshud's classic main menu.
mainmenuplaylistentry-alternate.res
matchmakingdashboardplaylist-alternate.res
matchmakingplaylist-alternate.res
                                  rayshud's alternate game mode picker.
                                  These three belong together: enable all three or none.

Do not enable hudplayerhealth-cross.res and hudplayerhealth-broesel.res together.

Streamer mode
-------------
Hides player names, avatars and chat, so you can stream or record without showing who is
in the match: crosshair names, disguise name, killer name, kill feed names, scoreboard,
spectator, voice chat, vote caller, win panels, match summary, party and rank panels.

To switch it ON : rename the folder "_streamermode" to "streamermode".
To switch it OFF: rename it back to "_streamermode".
Then restart the game. Streamer mode wins over every other option.

How it works
------------
Each file that has options is split in two inside resource/ui:

  hudplayerclass.res        only a list of "#base" lines
  hudplayerclass-base.res   the real layout

The list names the streamer mode file first, then the option files in "_enabled", and
the real layout last. The game takes
every setting from the first file that has it, and skips files that are not there. So an
option file only needs the few settings it changes.

You can write your own option the same way: copy one of the files here, keep only the
settings you want to change, and give it a name that is listed in the matching
resource/ui file.

The option files in this folder are written by tools/customizations.py from rayshud's own
variants. The tools and those variants are in the HUD's repository, not in the release zip:
https://github.com/jiaweing/mysthud2
Do not edit the written files by hand: run the script again. After any change, run
tools/check.py: it finds missing files, wrong upper or lower case in file names (which only
breaks on Linux and Steam Deck) and option settings that point at a control the layout does
not have.
