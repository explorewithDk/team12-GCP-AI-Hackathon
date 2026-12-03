"""One-command launcher for Call Me Alert."""

from __future__ import annotations
import uvicorn
import os
import subprocess
import sys
from pathlib import Path

FALLBACK_PY312 = Path(r"C:\Program Files\Python312\python.exe")

try:
    import uvicorn
except ModuleNotFoundError:
    if (
        FALLBACK_PY312.exists()
        and Path(sys.executable).resolve() != FALLBACK_PY312.resolve()
        and os.environ.get("CALL_ME_ALERT_REEXEC") != "1"
    ):
        env = os.environ.copy()
        env["CALL_ME_ALERT_REEXEC"] = "1"
        raise SystemExit(
            subprocess.call([str(FALLBACK_PY312), __file__, *sys.argv[1:]], env=env)
        )
    print(
        "Missing dependencies in current Python interpreter. Run:\n"
        f'  "{sys.executable}" -m pip install -r requirements.txt'
    )
    raise

from app.config import settings


if __name__ == "__main__":
    print(f"Starting Call Me Alert on http://{settings.app_host}:{settings.app_port}")
    uvicorn.run(
        "app.main:app",
        host=settings.app_host,
        port=settings.app_port,
        reload=False,
    )
