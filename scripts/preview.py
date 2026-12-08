"""Serve the local pilot and the shared Open Seforim assets."""
import sys

sys.stdout.reconfigure(encoding="utf-8")

from functools import partial
from http.server import ThreadingHTTPServer
from io import BytesIO
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT.parent / "openseforim-site"
sys.path.insert(0, str(SHARED / "tools"))
import serve_all

SLUG = "meiri-avot-introduction"
serve_all.MOUNTS[SLUG] = ROOT / "docs"


class PreviewHandler(serve_all.Handler):
    def send_head(self):
        if urlsplit(self.path).path != "/assets/os.js":
            return super().send_head()
        script = (SHARED / "assets" / "os.js").read_bytes()
        # The production catalogue generates this mapping when a reader is registered.
        script = script.replace(
            b"/*TITLES*/{", b'/*TITLES*/{"meiri-avot-introduction":"Introduction to Avot",', 1
        )
        self.send_response(200)
        self.send_header("Content-Type", "text/javascript; charset=utf-8")
        self.send_header("Content-Length", str(len(script)))
        self.end_headers()
        return BytesIO(script)


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8769
    handler = partial(PreviewHandler, directory=str(SHARED))
    with ThreadingHTTPServer(("127.0.0.1", port), handler) as server:
        print(f"http://127.0.0.1:{port}/{SLUG}/", flush=True)
        server.serve_forever()
