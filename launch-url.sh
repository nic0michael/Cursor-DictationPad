#!/usr/bin/env bash
# Opens DictationPad in the default browser (normal window, not an IDE iframe).
URL="${1:-http://localhost:8000}"
case "$(uname -s 2>/dev/null)" in
  Darwin) open "$URL" ;;
  MINGW*|MSYS*|CYGWIN*) cmd.exe //c start "" "$URL" 2>/dev/null || true ;;
  *) command -v xdg-open >/dev/null 2>&1 && xdg-open "$URL" ;;
esac
