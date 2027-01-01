#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"

BLOOD="${BLOOD:-blood}"
if ! command -v "$BLOOD" >/dev/null 2>&1; then
  if [[ -x "$HOME/.blood/bin/blood" ]]; then
    BLOOD="$HOME/.blood/bin/blood"
  else
    echo "error: blood compiler not found on PATH or at ~/.blood/bin/blood" >&2
    exit 1
  fi
fi

APP="$ROOT/Blood Money.app"
MACOS_DIR="$APP/Contents/MacOS"
RES_DIR="$APP/Contents/Resources"

echo "==> Checking package"
"$BLOOD" check

echo "==> Running tests"
"$BLOOD" test

echo "==> Building native binary"
"$BLOOD" build --release -o blood_money

echo "==> Assembling Blood Money.app"
rm -rf "$APP"
mkdir -p "$MACOS_DIR" "$RES_DIR"
cp blood_money "$MACOS_DIR/blood_money"
chmod +x "$MACOS_DIR/blood_money"
cp macos/Info.plist "$APP/Contents/Info.plist"

if [[ ! -f "$ROOT/macos/AppIcon.icns" ]]; then
  echo "==> Rendering Mac app icon"
  python3 "$ROOT/macos/render_icon.py"
fi
cp macos/AppIcon.icns "$RES_DIR/AppIcon.icns"

echo "==> Signing Blood Money.app"
codesign --force --deep --sign - "$APP"

echo "ok: built $APP"
echo "open \"$APP\""
