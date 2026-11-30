#!/bin/bash
# Double-click this file in Finder, or run it from any Terminal folder.
# It always starts the demo from the project directory and opens the page.
cd "$(dirname "$0")" || exit 1

PORT="${PORT:-8765}"
export PORT
URL="http://localhost:$PORT"

if python3 - "$PORT" <<'PY'
import socket, sys
port = int(sys.argv[1])
sock = socket.socket()
sock.settimeout(0.5)
sys.exit(0 if sock.connect_ex(("127.0.0.1", port)) == 0 else 1)
PY
then
  echo "Demo is already running at $URL"
  open "$URL"
  exit 0
fi

echo "Starting AgentX demo on $URL"
echo "Press Ctrl+C to stop."
open "$URL"
exec python3 demo_server.py
