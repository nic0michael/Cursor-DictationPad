#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PID_FILE="${ROOT}/.dictationpad.pid"

if [[ ! -f "$PID_FILE" ]]; then
  echo "No PID file; nothing to stop."
  exit 0
fi

PID="$(tr -d ' \r\n' <"$PID_FILE")"
if [[ -z "$PID" ]]; then
  echo "PID file empty; removing stale file."
  rm -f "$PID_FILE"
  exit 0
fi
if kill -0 "$PID" 2>/dev/null; then
  kill "$PID"
  echo "Stopped DictationPad (PID $PID)"
else
  echo "Process $PID not running"
fi
rm -f "$PID_FILE"
