# DXVK for ElDewrito 0.7

## Patch updater for Windows

[Download ElDewrito DXVK Updater 1.1.6](https://github.com/duckfudge/eldewrito-dxvk/releases/tag/updater-v1.1.6).
Extract the entire ZIP and run `ElDewritoDXVKUpdater.exe`. Python is included.
Players using 1.0.x must install this ZIP manually once, preferably in a fresh
folder. Keep `_dxvk_updater` beside the executable. Future program updates are
offered inside the app and ask separately from patch installation.
If an update from 1.1.0 or 1.1.1 fails, extract the latest ZIP to a fresh folder
and keep the old folder/cache. The first restart uses your existing helper.
Check your selected game folder after upgrading from an older release.

Version 1.1.6 rechecks the game build and files before making changes, protects
backups during recovery and keeps the window responsive during downloads.
If cleanup is pending, close programs holding the backup open and select
**Check again**. If recovery detects conflicting edits, save them separately
and keep `.dxvk-updater` and any program recovery files intact.

Choose your game folder containing `eldorado.exe`; the app checks for patches when
opened and asks before installing. It also offers repair and restore controls.
Keep the game closed while installing or restoring a patch.
The remembered game folder is preferred. Repair preserves the previous patch
revision and retains a separate pre-repair backup; Undo restore reverses restoration.

The updater manages `d3d9.dll`, `dxvk.conf`, and `eldorado.dxvk-cache`. It preserves
a backup of affected files, and normal shader-cache growth does not trigger updates.
Updater application downloads and DXVK patch releases are published separately.

[Updater source and maintenance documentation](https://github.com/duckfudge/eldewrito-dxvk-updater).

## Manual installation

How to use: Download the zip from https://github.com/duckfudge/eldewrito-dxvk/releases/latest and unzip the files into your ElDewrito folder.
You will have d3d9.dll, dxvk.conf, and eldorado.dxvk-cache in the same folder as eldorado.exe.

Support on HaloBase: https://discord.gg/PxPNNteChR

Caches merged with: https://github.com/Micro-Wave-Oven/dxvk-cache-tool

Credit to @microwave.oven. and @minelelol on Discord for their research and work into DXVK for ElDewrito.
