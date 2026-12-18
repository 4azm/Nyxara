# Contributing to Nyxara

Most of the source code of Nyxara is not public. These are the parts that everyone can help with, code included:

| What | How |
| --- | --- |
| Code: where mods go for VODKA, larp, ViceHook and VISE | Change `code/places.py` and add a case to `code/test_places.py` |
| Code: the check of this repository | Change `.github/check.py` |
| Something does not work | [Open an issue](https://github.com/4azm/Nyxara-Mod-Manager/issues/new/choose) and add the report from *Crash help* |
| An idea | [Open an issue](https://github.com/4azm/Nyxara-Mod-Manager/issues/new/choose) |
| A wrong or clumsy translation | Change `translations/words.csv` |
| Settings for a game build | Add them to `adapters/registry.json` |
| The guide | Change `docs/guide.md` |

## Send a change

1. Open the file on GitHub and choose the pencil. GitHub makes a copy of the repository for you.
2. Make your change and choose *Propose changes*.
3. Open the pull request, and keep the line about the contributor terms in its description.

A check then runs by itself and says what is wrong, if anything. The owner decides what is merged.

## Code

`code/places.py` is the file that Nyxara itself uses to decide into which folder of a launcher each file of a mod goes. It needs
Python 3.12 or newer and nothing else.

1. Add your mod to `CASES` in `code/test_places.py`: what it holds, and where each file has to be.
2. Run `python code/test_places.py`. Your case fails.
3. Change `code/places.py` until every case passes, then open the pull request. Say which loader reads the file there, with a link to
   its source code or documentation.

Accepted changes are in the next release of Nyxara.

## Translations

`translations/words.csv` holds every sentence of the window: English, Spanish, Russian. Leave the English column as it is,
because Nyxara finds a sentence by it. A corrected sentence is in the next release.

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

Nyxara reads this file from the `main` branch when someone updates the list of adapters, so say in your pull request how you
tested the entry.

## For people who make mods

Add a `mod.json` to your mod and Nyxara knows its name, version and what it needs. `mod.schema.json` describes every field, and
[the guide](docs/guide.md#describing-a-mod) has an example. This needs no change here.

## Contributor terms

By submitting a contribution you agree that:

1. You hand your copyright ownership of the code to the Nyxara Owner.
2. You give the owner of Nyxara a permanent, worldwide, free, non-exclusive and irrevocable licence to use, change, publish,
   distribute, sublicense and sell your contribution as part of Nyxara, under the present licence or any other, including a
   patent licence for what your contribution covers.
3. You wrote the contribution, or have the right to submit it, and your employer does not object. Name any text or artwork by
   others, with its licence.
4. It contains no game files, leaked material, keys or malware.
5. You are not paid for it, unless the owner agreed to that in writing.
6. It is provided "as is", without warranty.

These terms are the separate agreement for contributions, in place of the repository's licence.
