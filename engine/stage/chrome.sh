#!/bin/sh
# Containers run as root, where Chromium refuses to start with its sandbox. We only ever open our own local files with it.
exec "${CHROME_BIN:-/opt/pw-browsers/chromium}" --no-sandbox "$@"
