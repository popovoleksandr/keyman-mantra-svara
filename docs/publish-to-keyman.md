# Publishing on keyman.com

keyman.com builds its keyboards from the [keymanapp/keyboards](https://github.com/keymanapp/keyboards) repository, so a keyboard is published with a pull request there. The Keyman team reviews it; after the merge it appears on keyman.com and updates itself on users' computers.

This project already meets their requirements: the MIT license, the file layout, an ID in lower case, the help pages in `source/help`, and a build without warnings (`kmc build -W --for-publishing`).

## Submit

Run this next to the `keyman-mantra-svara` folder, with [GitHub CLI](https://cli.github.com) signed in:

    gh repo fork keymanapp/keyboards --clone -- --depth 1
    cd keyboards
    git switch -c mantra_svara
    mkdir -p release/m/mantra_svara
    git -C ../keyman-mantra-svara archive HEAD mantra_svara.kpj README.md HISTORY.md LICENSE.md source extras | tar -x -C release/m/mantra_svara
    git add release/m/mantra_svara
    git commit -m "[mantra_svara] New keyboard"
    git push -u origin mantra_svara
    gh pr create --repo keymanapp/keyboards --title "[mantra_svara] New keyboard" --web

The last command opens the pull request in the browser. Suggested text:

> Sanskrit transliteration with the svara marks of Vedic mantra books, in Latin (IAST) and Cyrillic (Russian and Ukrainian). The typing rules follow The Heidelberg Input Solution.
>
> The package contains three keyboards, because they share one set of rules and one manual. If you prefer one keyboard per folder, I can split them.
>
> Tested on Linux. Source: https://github.com/popovoleksandr/keyman-mantra-svara

Leave "Allow edits by maintainers" on.

## What the reviewers may ask

* **Splitting the package.** Their guide asks for one keyboard per folder, and no other project in the repository has several `.kmn` files. The usual form for a set is one folder per keyboard (`release/m/mantra_svara`, `mantra_svara_ru`, `mantra_svara_uk`) and, if wanted, a bundle in `release/packages`.
* **A touch layout.** It is recommended but not required. Without it the keyboards are offered for Windows, macOS, Linux and the web, not for phones.
* **Tests on Windows and macOS.** Type the example from the manual there first.

## Updating later

1. Change the keyboards, raise `&KEYBOARDVERSION` in the three `.kmn` files and add an entry to `HISTORY.md`.
2. Commit, then `git tag v1.4.0 && git push origin main v1.4.0`. GitHub Actions publishes the release.
3. Repeat the steps above with the title "[mantra_svara] Update to 1.4.0". Run `gh repo sync` in the fork first.
