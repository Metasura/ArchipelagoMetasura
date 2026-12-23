# Burnout 3 Setup Guide

## ⚠️ WARNING
- You need a PS2 Burnout 3 US ISO (`SLUS-21050`).
- You need PCSX2 Lastest Stable (`v2.6.3`). (Nightly might not work for some reason).
- After each Race or Crash go back to the main menu (If you don't you might see location that you don't have/don't see ones you do).

## PCSX2 Settings
- Enable PINE in PCSX2
  - In PCSX2, Under Tools, **Check** Show Advanced Settings.
  - In PCSX2, System ---> Settings ---> Advanced tab ---> PINE Settings, **Check** Enable and ensure Slot is set to 28011.
- Download the latest pnach file from release
  - Launch the game a first time.
  - In PCSX2, Under Tools, Click on Edit Patch.
  - A text editor should pop up paste the content of the pnach file inside and save.
  - Close the game and launch it again a popup will show that a patch as been loaded.
- Do not enable Nehalem's "Crash on demand" or "Road Rage time limit" patches at the same time: they write to the same memory as the DeathLink code of this pnach.

## Connecting
- Launch the game in PCSX2, then open the Burnout 3 Client from the Archipelago Launcher and connect to the room.
