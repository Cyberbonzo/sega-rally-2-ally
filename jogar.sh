#!/usr/bin/env bash
set -euo pipefail
ROOT="$HOME/Games/SegaRally2Native"
GAME="$ROOT/game"
PROTON="$HOME/.local/share/Steam/steamapps/common/Proton 11.0/proton"
test -s "$ROOT/install-verification.json"
test -f "$GAME/SegaRally2.exe"
mkdir -p "$ROOT/compatdata" "$ROOT/logs"
export STEAM_COMPAT_CLIENT_INSTALL_PATH="$HOME/.local/share/Steam"
export STEAM_COMPAT_DATA_PATH="$ROOT/compatdata"
unset LD_PRELOAD
SR2_AVAILABLE_REVISION="$(python3 "$ROOT/check-update.py" "$ROOT/install-verification.json" 2>>"$ROOT/logs/game.log")"
export SR2_AVAILABLE_REVISION
cd "$GAME"
exec "$PROTON" waitforexitandrun "$GAME/SegaRally2.exe" >>"$ROOT/logs/game.log" 2>&1
