# <img src="logo.png" width="36" height="36" align="absmiddle" alt="Nyxara Logo" /> Contributing to Nyxara


Nyxara is proprietary software owned by **Aciseus** (`https://github.com` / Discord: `@aciseus`). While the source code is public so anyone can inspect it, fork it on GitHub, and submit improvements, all use and distribution remain governed by the repository's [`LICENSE.md`](LICENSE.md) (All Rights Reserved).

Here is how you can help:

| What | How |
| --- | --- |
| Code: where mods go for VODKA, larp, ViceHook and VISE | Change `code/places.py` and add a case to `code/test_places.py` |
| Code: the check of this repository | Change `.github/check.py` |
| Something does not work | [Open an issue](https://github.com) and add the report from *Crash help* |
| An idea | [Open an issue](https://github.com) |
| A wrong or clumsy translation | Change `translations/words.csv` |
| Settings for a game build | Add them to `adapters/registry.json` |
| The guide | Change `docs/guide.md` |

## Send a change

1. Fork the repository on GitHub (or open a file and click the pencil icon to let GitHub create a fork for you).
2. Clone your fork locally if needed to test your changes under the limited evaluation/contribution permission in [`LICENSE.md`](LICENSE.md).
3. Make your change and open a Pull Request against `main`, keeping the contributor terms line in the Pull Request description.

An automated check runs on every Pull Request and flags any issues. Aciseus decides what gets merged.

## Code

`code/places.py` is the file that Nyxara itself uses to decide into which folder of a launcher each file of a mod goes. It needs Python 3.12 or newer and nothing else.

1. Add your mod to `CASES` in `code/test_places.py`: what it holds, and where each file has to be.
2. Run `python code/test_places.py`. Your case fails.
3. Change `code/places.py` until every case passes, then open the Pull Request. Say which loader reads the file there, with a link to its source code or documentation.

Accepted changes are included in the next release of Nyxara.

## Translations

`translations/words.csv` holds every sentence of the window: English, Spanish, Russian. Leave the English column as it is, because Nyxara finds a sentence by it. A corrected sentence appears in the next release.

- `{n}`, `{a}` and similar stand for a number, name or word. Keep them; you may move them.
- `{n:mod|mods}` picks the form that fits the number. Russian has three forms: `{n:мод|мода|модов}`.

## Settings for a game build

Each entry in `adapters/registry.json` tells Nyxara where one build of the game expects its files:

| Field | Meaning |
| --- | --- |
| `id` | Short name of your choice: small letters, digits, `.`, `_` and `-` |
| `name` | The name people see |
| `executable` | Always `game_scarlett_master.exe` |
| `plugin_dir`, `script_dir`, `archive_dir`, `cache_dir` | Folders inside the game folder, or empty for the game folder itself |
| `launch_args` | Extra words for the start of the game, as a list |

Nyxara reads this file from the `main` branch when someone updates the list of adapters, so say in your Pull Request how you tested the entry.

## For people who make mods

Add a `mod.json` to your mod and Nyxara knows its name, version and what it needs. `mod.schema.json` describes every field, and [the guide](docs/guide.md#describing-a-mod) has an example. This needs no change here.

## Contributor terms

By submitting a Pull Request or contribution to this repository, you agree that:

1. **Ownership & License Grant:** You transfer and assign all copyright ownership of your contribution to **Aciseus** (`https://github.com` / Discord: `@aciseus`) ("the Copyright Holder"), and to the extent any rights cannot be assigned, you grant the Copyright Holder a perpetual, worldwide, royalty-free, non-exclusive, irrevocable license to use, modify, publish, distribute, sublicense, and include your contribution as part of Nyxara under the repository's [`LICENSE.md`](LICENSE.md) or any future terms.
2. **Fork & Local Testing Limits:** Your fork and local copy of the repository remain strictly subject to [`LICENSE.md`](LICENSE.md)—you may not redistribute, publish, share, host, or sell your fork or any modified version outside of submitting Pull Requests back to this repository.
3. **Original Work:** You wrote the contribution yourself, or have full legal right to submit it, and any employer does not claim rights over it. Clearly credit any third-party text or assets along with their license.
4. **No Prohibited Content:** Your submission contains no copyrighted game files, leaked material, private keys, or malware.
5. **Unpaid & As-Is:** Contributions are voluntary and unpaid unless agreed otherwise in writing by Aciseus, and are provided "as is" without warranty.
