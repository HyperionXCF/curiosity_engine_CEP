import os
import secrets
import socket
import sys
from pathlib import Path

import uvicorn
from dotenv import load_dotenv
from fastapi.staticfiles import StaticFiles
from starlette.middleware.trustedhost import TrustedHostMiddleware


def run(data_directory: Path, frontend_directory: Path) -> None:
    data_directory.mkdir(parents=True, exist_ok=True)
    load_dotenv(data_directory / ".env")
    os.environ["CURIOSITY_DESKTOP"] = "1"
    os.environ["DATABASE_URL"] = f"sqlite:///{(data_directory / 'accounts.sqlite3').as_posix()}"
    os.environ["SECRET_KEY"] = secrets.token_urlsafe(48)

    from main import app

    app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1"])
    app.mount("/", StaticFiles(directory=frontend_directory, html=True))

    config = uvicorn.Config(app, access_log=False)
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        print(listener.getsockname()[1], flush=True)
        uvicorn.Server(config).run(sockets=[listener])


if __name__ == "__main__":
    run(Path(sys.argv[1]), Path(__file__).with_name("web"))
