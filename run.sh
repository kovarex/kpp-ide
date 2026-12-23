#!/bin/sh
# Builds kpp-ide from this folder and starts it: ./run.sh [FOLDER]. With --pull first: the newest code from GitHub.
set -e
here="$(cd "$(dirname "$0")" && pwd)"
if [ "$1" = "--pull" ]; then
  shift
  git -C "$here" pull --ff-only
fi
(cd "$here" && kpp release kpp-ide)
exec "$here/build/release/kpp-ide" "$@"
