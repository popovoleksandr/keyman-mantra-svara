#!/bin/bash
# Install the keyboards on Omarchy: the Keyman module for fcitx5, then the
# keyboards themselves, then their entries in the Super+I switcher.
# Run it again to update them. It takes build/mantra_svara.kmp if you have built
# it, otherwise the latest release from GitHub.
set -euo pipefail

here=$(dirname "$(readlink -f "$0")")
kmp="$here/../build/mantra_svara.kmp"
data="${XDG_DATA_HOME:-$HOME/.local/share}/keyman"
dest="$data/mantra_svara"
release=https://github.com/popovoleksandr/keyman-mantra-svara/releases/latest/download/mantra_svara.kmp
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

if [[ ! -f $kmp ]]; then
  echo "== Downloading the keyboards"
  kmp="$work/mantra_svara.kmp"
  curl -fL --progress-bar -o "$kmp" "$release"
fi

wanted=$(. "$here/fcitx5-keyman/PKGBUILD" && echo "$pkgver-$pkgrel")
installed=$(pacman -Q fcitx5-keyman 2>/dev/null | cut -d' ' -f2 || true)
if [[ $installed != "$wanted" ]]; then
  echo "== Building and installing fcitx5-keyman $wanted (asks for your password)"
  mkdir "$work/module"
  cp "$here"/fcitx5-keyman/* "$work/module"
  (cd "$work/module" && makepkg -sir)
fi

echo "== Copying the keyboards"
mkdir -p "$dest"
bsdtar -xf "$kmp" -C "$dest"
# What the bar shows, so that they differ from the ordinary RU and UK layouts
echo 'ॐLA' >"$dest/mantra_svara.label"
echo 'ॐRU' >"$dest/mantra_svara_ru.label"
echo 'ॐUK' >"$dest/mantra_svara_uk.label"
echo 'ॐHI' >"$dest/mantra_svara_hi.label"
echo 'ॐBN' >"$dest/mantra_svara_bn.label"
# Versions before 1.3.0 were called sanskrit_svara; fcitx5 drops their entries
rm -rf "$data/sanskrit_svara"

# The Hindi and Bengali keyboards type svara marks that only these fonts show
if compgen -G "$dest/*.ttf" >/dev/null; then
  echo "== Installing the fonts of the package"
  fonts="${XDG_DATA_HOME:-$HOME/.local/share}/fonts/MantraSvara"
  mkdir -p "$fonts"
  cp "$dest"/*.ttf "$fonts"
  fc-cache -f "$fonts"
fi

echo "== Adding them to fcitx5"
omarchy-restart-xcompose
ids=(keyman:mantra_svara keyman:mantra_svara_ru keyman:mantra_svara_uk keyman:mantra_svara_hi keyman:mantra_svara_bn)
for attempt in {1..50}; do
  found=$(busctl --user call org.fcitx.Fcitx5 /controller org.fcitx.Fcitx.Controller1 AvailableInputMethods 2>/dev/null || true)
  [[ $found == *"\"${ids[-1]}\""* ]] && break
  sleep 0.2
done
for id in "${ids[@]}"; do
  /usr/bin/python3 "${OMARCHY_PATH:-/usr/share/omarchy}/default/input-methods/typing_setup.py" add "$id"
done

echo "Done. Super+I switches keyboards, Super+Shift+I goes back."
