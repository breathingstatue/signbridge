from __future__ import annotations

import contextlib
import functools
import os
import socket
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import webview


APP_NAME = "SignBridge Church Captioner"


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:
        return


def resource_root() -> Path:
    if hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS)  # type: ignore[attr-defined]
    return Path(__file__).resolve().parents[1]


def app_source_dir() -> Path:
    return resource_root() / "src"


def find_free_port() -> int:
    with contextlib.closing(socket.socket(socket.AF_INET, socket.SOCK_STREAM)) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def start_static_server(directory: Path) -> tuple[ThreadingHTTPServer, int]:
    port = find_free_port()
    handler = functools.partial(QuietHandler, directory=str(directory))
    server = ThreadingHTTPServer(("127.0.0.1", port), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, port


def main() -> None:
    src_dir = app_source_dir()
    if not src_dir.exists():
        raise RuntimeError(f"Application source folder not found: {src_dir}")

    server, port = start_static_server(src_dir)
    url = f"http://127.0.0.1:{port}/index.html"

    os.environ.setdefault("PYWEBVIEW_GUI", "edgechromium")

    try:
        webview.create_window(
            APP_NAME,
            url,
            width=1280,
            height=820,
            min_size=(980, 680),
            text_select=True,
        )
        webview.start(debug=False, private_mode=False)
    finally:
        server.shutdown()
        server.server_close()


if __name__ == "__main__":
    main()
