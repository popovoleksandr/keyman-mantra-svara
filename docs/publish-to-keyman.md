# Publishing Mantra Svara on keyman.com

Keyman reviews keyboard sources through pull requests to [keymanapp/keyboards](https://github.com/keymanapp/keyboards). A GitHub release in this project updates the downloads here. It does not submit a keyboard to Keyman.

Keyman reviews one keyboard per pull request, so each layout is submitted on its own. For a first submission the team advises taking one keyboard through to approval before sending the next.

## Prepare the source files

Follow [Keyman's layout for related keyboards](https://help.keyman.com/developer/keyboards/advanced/step-4). The five layouts keep the keyboard IDs they have here.

| Keyman project | Contents | First submission |
|---|---|---|
| `release/m/mantra_svara` | Latin (IAST), English manual | [#4289](https://github.com/keymanapp/keyboards/pull/4289) |
| `release/m/mantra_svara_ru` | Russian Cyrillic, Russian manual | [#4290](https://github.com/keymanapp/keyboards/pull/4290) |
| `release/m/mantra_svara_uk` | Ukrainian Cyrillic, Ukrainian manual | [#4291](https://github.com/keymanapp/keyboards/pull/4291) |
| `release/m/mantra_svara_hi` | Devanagari, Hindi manual | [#4292](https://github.com/keymanapp/keyboards/pull/4292) |
| `release/m/mantra_svara_bn` | Bengali script, Bengali manual | [#4293](https://github.com/keymanapp/keyboards/pull/4293) |

In this repository, `mantra_svara.kmp` still installs all five layouts. In the Keyman submission, `mantra_svara.kmp` installs the Latin layout only. Keep this distinction in the pull request so the reviewers can check the update path for existing users.

From the root of this project, export the sources into a new directory with Python 3.9 or newer.

```sh
python3 extras/prepare-keyman.py build/keyman-export
```

The exporter copies keyboard rules, visual layouts, touch layouts and icons without changing them. It creates package metadata, localized welcome pages and web help. The Hindi and Bengali projects also get their fonts, Mantra Svara Devanagari and Mantra Svara Bengali, next to the package source: without them the svara marks of these keyboards do not show. The fonts for the transliteration remain optional and are linked from the manuals.

The exporter also writes `release/packages/mantra_svara_all`, a combined project that references the five keyboard sources. It is not submitted for now: Keyman takes a package only after its keyboards, and recommends that people download the keyboards individually.

## Build in a Keyman checkout

Start a branch for each keyboard from the current upstream `master` in a clean checkout. The following example assumes a sibling checkout called `keyboards` and takes the Hindi layout. Check that the target folder is new before copying it. In a sparse checkout, add the folder first with `git sparse-checkout add release/m/mantra_svara_hi`.

```sh
cd ../keyboards
git switch --no-track -c mantra_svara_hi origin/master
cp -R ../keyman-mantra-svara/build/keyman-export/release/m/mantra_svara_hi release/m/
./build.sh configure
./build.sh build -k release/m/mantra_svara_hi
```

Check that the compiler reports a successful build. The project's `build/` folder should contain its `.kmp`, its `.keyboard_info` and a web keyboard.

## Review and submit

Check the installer, including the name, language tags, keyboard diagram and welcome page. Run the typing tests in this repository with Keyman Core. Use `python3 tests/test_same_rules.py --all` and `python3 tests/test_same_rules_indic.py --all` for the full comparisons. The tests read `build/<id>.kmx` here; to test the files built in the Keyman checkout, copy them there.

Stage only the keyboard's folder. Leave generated files and the build directory out of the pull request.

```sh
git add release/m/mantra_svara_hi
git diff --cached --check
git diff --cached --stat
```

After review, push the branch to your fork and open [a pull request against Keyman's master branch](https://help.keyman.com/developer/keyboards/advanced/step-5). Include the layout ID, package naming, supported platforms and test results. Name the pull requests of the other layouts and say which one to review first. Keep the release here and the submission to Keyman separate.

Keyman's build check on the pull request fails until the team starts it. When the files are complete, post a "Ready for review" comment: the team waits for it.

## Later updates

Update the keyboard versions in the five `.kmn` files, their entries in `source/mantra_svara.kps` and `HISTORY.md`. Regenerate the export in a fresh directory and review the changes against the latest upstream files before copying them. Preserve any fixes made by the Keyman team. An update is again one pull request per keyboard.
