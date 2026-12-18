# Changelog

## 2.1.4

- Mods, plugins and scripts go exactly where VODKA, larp, ViceHook and VISE load them. Their own source code is the rule.
- Plugins for VISE are recognized for certain, and go into `plugins` beside the launcher. Plugins for ViceHook always go straight into `mods`.
- Scripts and plugins that are packed in extra folders are put where they are loaded, with their settings beside them.
- VISE is found beside the launcher by itself. When a mod needs it and it is missing, Nyxara installs it there.
- Single models and textures, and data files, go into the folders that VISE reads them from.
- Nyxara tells you when *Native mods* is switched off in the VODKA launcher.

## 2.1.3

- *Install* does everything by itself: the mod goes into the folders of your launcher (VODKA, larp and others), also before you have
  chosen a game folder. ViceHook is fetched and installed when a mod needs it, without a question.
- When a project offers several files, Nyxara takes the one that fits your launcher and Windows.
- New pictures for every section of RPF Manager, and for folders, archives, textures and files.
- Updates are also noticed when an author replaces a file without a new version number.

## 2.1.2

- Indexing no longer waits for file names. It reads your archives straight away and says which one it is reading. Every tab of RPF
  Manager shows its own progress, and the archives it needs come first.
- *Install* in Browse gets the file and installs it with one click, inside Nyxara. If a site wants something first, its page opens in
  a window of Nyxara. Afterwards you see in which folder the mod is.
- Plugins go where their loader reads them: VISE's plugins and scripts into the folders of VISE, all others into your mods folder.
- Game folders stays empty until you search or choose. Automatic Search leaves a row empty rather than guess: it skips the mods
  folders of other games, incomplete copies, and downloads of VISE that are not beside your launcher.
- The icons of Cutscenes and Interiors are whole again.

## 2.1.1

- A maximized window fills the screen to its edges. The window behind it no longer shows along the top and sides.

## 2.1.0

- RPF Manager reads the game as soon as you open it, and tells you how far it is. Stop works. *Index* at the top reads
  everything again.
- It reads the whole folder that holds `game_scarlett_master.exe`, and the tree carries that folder's real name.
- Map: the whole map in 3D, put together from your own game files. Click a part to see what it is, find its model, or save its
  textures, picture or raw file. With time of day, weather look, layers, places to jump to, and walking on foot.
- Audio: listen to the sounds in a bank, and save one or all of them.
- *Open* on a drawable shows it large, with its textures, materials, bytes and export. Save a picture or record an `.mp4`.
- After every save the place is shown, with buttons to copy it or open the folder.
- Each mod's page or GitHub project is checked for a newer version while Nyxara is open.
- Game folders finds your folders by itself, makes the mods folder when it is missing, and has an optional row for VISE.
  Accepting the notice leads there the first time.
- Smooth scrolling on every page. It can be turned off in Settings.
- Mods without a picture show their first letters instead of a made-up cover.

## 2.0.1

- The list of mods shows what is in the mods folder of your launcher (VODKA, larp, VIctory or darner), also what you put there
  yourself. Files stay where they are, and changes in the folder show while Nyxara is open.
- Each launcher keeps its own mods: choose another launcher, and the list shows that one's folder.
- Name, picture, description and author come from the mod's page on GTA6-Mods.io or GTA6-Mods.fr. *Find its page* helps when the
  file name does not give the mod away.
- Parts of other mods, such as `ggml-base.dll`, are no longer listed as mods. They stay in the folder.
- The version comes from the plugin itself. When its author left it out, none is shown instead of 0.

## 2.0.0

- A completely new window: new pages for mods, profiles, conflicts, browsing, the game, logs, settings and the RPF Manager.
- English, Spanish and Russian. The language changes straight away, also in file dialogs and the tray.
- Conflicts can be settled line by line, and the merged file is used the next time you deploy.
- Profiles have pictures and can be shared with a code that holds the list of mods and their order.
- Thirteen themes, one of them with a colour of your own, three text sizes and reduced motion.
- Nyxara finds your game, launcher and mods folder by itself, and checks each one before you save.
- Copies of the game program are made before an update replaces it, and can be put back.
- RPF Viewer is now the RPF Manager.
- Nyxara.exe is larger, because the window is drawn by Qt WebEngine, which is inside it.

## 1.4.0

- RPF Viewer is now a full explorer: a tree of the game folder, files grouped by type with size and offset, back and forward,
  and every loose file as well as everything in the archives.
- Read the game: lists every archive, every archive inside it and every text table once, and keeps the result. After a game
  update only what changed is read again, and Mining shows what was added, removed and changed.
- Sections for vehicles, characters, clothes, weapons, animations, cutscenes, audio, text, shaders, map and interiors. All of
  it comes from your own game files.
- Models can be looked at in 3D, with their textures and parts. Any file can be read as bytes, or searched for names.
- Texture stores (`.ttpf`) open like folders. Single pictures can be replaced.
- Lists can be saved for a spreadsheet program.
- `.rar` mods open when WinRAR or 7-Zip is installed.

## 1.3.0

- Launch works through the program that runs your game (Foxhound, VIctory, darner, larp, VODKA). It used to start the Xbox
  file itself, which Windows cannot run.
- The window no longer freezes while the game writes its log, while mods are checked before a launch, while links open, or
  while the downloads folder is read.
- The game and the browser no longer inherit Nyxara's own DLL folder, which could crash them.
- A notice at every start, which has to be accepted.
- RPF Viewer replaces Game files. Its engine is part of Nyxara, so nothing has to be downloaded.
- Launch deploys your latest changes first, and can be stopped. Launch without mods is instant. A game that closes at once is explained.
- Find the broken mod: tries half of your mods at a time.
- Deploy only copies what changed. Undo the last deploy.
- Edit a mod's settings inside Nyxara. Choose between versions in one download. Make and share your own mods.
- Conflicts inside game archives, missing Visual C++ files and missing loaders are shown.

## 1.2.3

- Black and white look, artwork and logo included. Pictures of mods keep their own colours.
- Install in Browse no longer opens the mod's page. When a page says "hosted on GitHub" without the address, Nyxara finds
  the project by its name and author. When a release has a file per runner, it takes the one for yours.
- After installing, Nyxara reads every file back and checks that what loads it is there. The Status column then says
  "Ready in game", or what is missing, with one click to get it.
- Mods that only work beside the program that runs the game, such as a `dxgi.dll`, go there. Another tool's file in that
  place is never replaced.
- "Find it for me" looks for `victory.exe`, `darner.exe`, `larp.exe` and `vodka.exe` on your drives.
- Two mods that bring the same `ViceHook.dll` no longer overwrite each other. The newest one is used.
- Zip files whose folders are written with a backslash can be installed.
- Clearer list of mod files that were added by hand.

## 1.2.2

- Mod files added by hand: libraries in a folder, such as `bin\ggml-base.dll`, are no longer reported as plugins in the
  wrong folder. Such a folder is listed once and left alone.
- Moving a misplaced plugin takes everything beside it along.
- After a crash, Nyxara no longer says that it is already open.
- Saving no longer fails with "Access denied" when the same file is being read or scanned.
- Helper folders inside a mod's archive are installed with it.

## 1.2.1

- Installing several mods at once no longer fails with "staged copy is corrupt".
- A second start shows a message instead of opening a second window on the same library.
- Damaged settings fall back to their defaults, and a damaged library file can be set aside.
- Added an About window with the licences of everything inside Nyxara.

## 1.2.0

- Game files: browse, view, export, edit and replace files in `.rpf` archives, with vicerpf.
- New mods are switched on and placed in the right folder by themselves.
- Mod files that were added by hand are checked, and can be moved or taken over.
- Grid, list and compact view in Browse.
- Only `game_scarlett_master.exe` is accepted as the game file.
