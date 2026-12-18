# Nyxara guide

## What each section does

- **Mods**: library, load order, categories, trust scan and config editing.
- **Profiles**: separate setups, modpack import/export and optional separate save games.
- **Conflicts**: shows files changed by several mods and can combine edits to `.xml`,
  `.meta`, `.ini` and `.cfg` files. Comments in those files are not kept.
- **Game**: clean-game record, saved copies of your own game `.exe`, and detected loaders.
- **Browse**: one list of GTA 6 mods with the name, pictures and description from each mod's own
  page. A mod found on several sites is listed once. *Install* downloads GitHub-hosted mods inside
  Nyxara and checks them against GitHub's checksum. Files that are stored on a mod site come through
  Nyxara's built-in browser. If the site wants something first, its page opens in a window; if it cannot
  be reached that way, your own browser gets the file and Nyxara installs it when it arrives. *Updates* shows new versions with their release notes.
  Updating keeps your edited config files, and *Go back* returns to the previous version.
- **RPF Manager**: explore every file of the game, loose or in an archive, look at models in 3D, search every text, export files,
  and make or install mods that change them.
- **Crash help**: game logs, Windows error reports and the last mod mentioned before a crash.
- **Settings**: folders, deploy method, launch options and safety.

## Starting the game

`game_scarlett_master.exe` is a program for the Xbox, so Windows cannot start it by itself. Nyxara starts the program that
runs it: Foxhound, VIctory, darner, larp, VODKA, or another one with your own arguments (`{game}` stands for the game file).
*Launch without any mods* renames the mods folder to `mods (off)` while you play and changes it back afterwards. If Nyxara was
closed in the meantime, it does that at its next start.

Mods can be installed, sorted and switched on before you choose a game folder. Deploying and
launching need the folder that contains `game_scarlett_master.exe`. No other name is accepted.

## Where mods go

A mod is switched on and placed as soon as it is installed. You can turn that off in Settings. Nyxara asks first
when the safety check finds something, and waits when a required mod or the game folder is missing.

| Kind of mod | VODKA | larp |
| --- | --- | --- |
| Plugin (`.asi`), also for ViceHook | `mods` | `mods`, beside larp's `bin` folder |
| Lua mod for ViceHook | `mods\scripts\<mod>` | `mods\scripts\<mod>` |
| Plugin for VISE or ScriptHook-VI | `plugins` | `bin\plugins` |
| Luau script (`.luau`) | `scripts` | `bin\scripts` |
| Single models and textures, with VISE | `mods\stream` | `bin\mods\stream` |
| Data files, with VISE | `mods\common`, `mods\platform` | `bin\mods\common`, `bin\mods\platform` |
| Changed archives (`.rpf`) | `mods\rpf` | `mods\rpf` |

The programs that run the game load mods from their own `mods` folder, not from the game folder. Nyxara looks for
the folder of VIctory, darner, larp and VODKA; you can also choose it in Settings. Without one,
mods go into the game folder. Mods made of a `dxgi.dll` or a similar file only work beside the program that runs the
game, so they go there; choose that program under *Runner folder*. After installing, Nyxara reads every file back and
checks that what loads it is there. *Ready in game* means both are right; it does not mean that the mod has no bugs. The table above shows where each kind goes. A file that has the name of one of the game's own files, such as an upscaler `.dll`, takes its
place in the game folder; the original is kept and comes back when you remove the mod.

Nyxara also watches both folders. Plugins, scripts and archives that you add by hand are checked (64-bit plugin,
not cut short, made for GTA VI, right folder) and listed on the Mods page, where you can take them over, take them
out of the game, or leave them alone. Use *Record clean game* on the Game page first: without that record, a
hand-added `.dll` or `.rpf` in the game folder cannot be told from the game's own.

## RPF Manager

RPF Manager is built into Nyxara. Its engine is based on vicerpf by Ethan Aldrich (MIT licence, see
`THIRD_PARTY_NOTICES.txt`). It reads the keys from your own game file each time and stores none. Changed archives are
new files in the mods folder; the game's archives are never written to. They only work with a loader, `vicerpf_mods.dll`,
which Nyxara puts in place first. The file keeps that name because other tools look for it. Models can be looked at
in 3D and exported for a 3D program.

Nyxara starts reading when you open RPF Manager: every file and every text of your game once. The list is kept in Nyxara's data
folder (`game_index.db`) and only read again where the game changed. *Stop* ends it; what was read so far is kept. The map is put
together from that list afterwards.

- **Map**: click a part for its name, model and place. *Find model* opens it in the file list, *Save texture* and *Save raw* write it
  to a folder of your choice. Roads and paths, grass, and the insides of buildings are not shown yet.
- **Audio**: click a sound to hear it, or save one or all of a bank.
- **Open** on a drawable: the model large, with textures, materials and bytes. The camera saves a picture, the film button records
  an `.mp4` (VP9 video; if your player does not show it, VLC does).

Animations, cutscene clips and shaders can be listed and read as bytes. Nyxara cannot play them or turn them back into code yet.

## Mod sites

Nyxara only reads what each site allows in its `robots.txt`, with at most four requests at a time,
and keeps the answers on disk. It starts when the program starts, so Browse is ready when you open it.

| Site | What Nyxara can do |
| --- | --- |
| GTA6-Mods.io | Lists every mod and reads each mod's page. When you press *Install*, Nyxara's built-in browser gets that one file, as your own browser would. Nothing is downloaded by itself. Mods stored on GitHub come from there. |
| GTA6-Mods.fr | Listed if the site lets apps read its list, otherwise linked below the mods. |

## Describing a mod

A mod can include a `mod.json`; `mod.schema.json` lists every field. For example:

```json
{"id": "better-traffic", "name": "Better Traffic", "version": "1.2.0", "author": "you",
 "requires": ["core-lib >=2.0"], "github": "you/better-traffic"}
```

## Keeping everything in one folder

Put an empty file named `portable.flag` beside `Nyxara.exe`. Nyxara then keeps its profiles,
settings, lists and logs in `NyxaraData` beside the program.

## Updating

The version box at the bottom of the sidebar checks for updates and can go back to an older release. Nyxara compares each
download with the checksum of that release before it replaces itself.
