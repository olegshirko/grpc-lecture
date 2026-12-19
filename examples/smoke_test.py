"""Smoke-тест примеров: поднимает сервер в отдельном процессе и запускает клиент all."""

import subprocess
import sys
import time
from pathlib import Path

PY = sys.executable
ROOT = Path(__file__).parent


def main():
    server = subprocess.Popen([PY, "server.py"], cwd=ROOT, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, text=True)
    try:
        # ждём строку готовности сервера
        deadline = time.time() + 10
        ready = False
        while time.time() < deadline:
            line = server.stdout.readline()
            if "server on" in line:
                ready = True
                break
            if server.poll() is not None:
                raise RuntimeError(f"server exited: {line}")
        if not ready:
            raise RuntimeError("server did not start in time")
        res = subprocess.run([PY, "client.py", "all"], cwd=ROOT, text=True,
                             capture_output=True, timeout=20)
        print(res.stdout, end="")
        if res.returncode != 0 or "RPC failed: StatusCode.INVALID_ARGUMENT" not in res.stdout:
            print(res.stderr, file=sys.stderr)
            raise SystemExit(1)
        print("SMOKE OK")
    finally:
        server.terminate()
        try:
            server.wait(timeout=5)
        except subprocess.TimeoutExpired:
            server.kill()


if __name__ == "__main__":
    main()
