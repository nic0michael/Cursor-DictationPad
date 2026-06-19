#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"
PID_FILE="${ROOT}/.dictationpad.pid"

if [[ -f "$PID_FILE" ]]; then
  OLD_PID="$(tr -d ' \r\n' <"$PID_FILE")"
  if [[ -n "$OLD_PID" ]] && kill -0 "$OLD_PID" 2>/dev/null; then
    echo "DictationPad already running (PID $OLD_PID)"
    exit 1
  fi
fi

# Support both Linux/Mac (.venv/bin) and Windows Git-Bash (.venv/Scripts)
if [[ -x "${ROOT}/.venv/Scripts/python" ]]; then
  VENV_PY="${ROOT}/.venv/Scripts/python"
elif [[ -x "${ROOT}/.venv/bin/python" ]]; then
  VENV_PY="${ROOT}/.venv/bin/python"
else
  echo "No venv found. Run one of:"
  echo "  python3 -m venv .venv && .venv/bin/pip install PyJWT && .venv/bin/pip install -e ./backend"
  echo "  python  -m venv .venv && .venv/Scripts/pip install PyJWT && .venv/Scripts/pip install -e ./backend"
  exit 1
fi

mkdir -p "${ROOT}/data"
LOG_FILE="${ROOT}/data/uvicorn.log"
export PYTHONPATH="${ROOT}/backend"

nohup "$VENV_PY" -m uvicorn dictationpad.main:app --host 127.0.0.1 --port 8000 >>"$LOG_FILE" 2>&1 &
echo $! >"$PID_FILE"

echo ""
echo "DictationPad started (PID $(tr -d ' \r\n' <"$PID_FILE"))."
echo ""
echo "  Frontend:    http://localhost:8000/"
echo "  Swagger UI:  http://localhost:8000/docs"
echo "  Log file:    $LOG_FILE"
echo ""
