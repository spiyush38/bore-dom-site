#!/usr/bin/env python3
"""Preview the site locally under the same /bore-dom-site/ sub-path GitHub Pages uses.

GitHub Pages project sites are served from https://<user>.github.io/<repo>/,
so absolute URLs such as /bore-dom-site/assets/... and the Flutter demo's
base-href only resolve when the files sit behind that prefix. This tiny server
reproduces that layout, including Pages' custom 404.html behaviour and the
MIME types the Flutter web build needs.

Run from the site directory:

    python preview.py [port]        # default port 8095

Then open http://127.0.0.1:8095/bore-dom-site/
"""

from __future__ import annotations

import http.server
import os
import sys
import urllib.parse

PREFIX = "/bore-dom-site"
SITE_DIR = os.path.dirname(os.path.abspath(__file__))
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8095


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=SITE_DIR, **kwargs)

    def log_message(self, fmt, *args):
        sys.stderr.write("%s %s\n" % (self.address_string(), fmt % args))

    def do_GET(self):
        parsed = urllib.parse.urlsplit(self.path)
        path = urllib.parse.unquote(parsed.path)
        if path in ("/", PREFIX):
            self.send_response(302)
            self.send_header("Location", PREFIX + "/")
            self.end_headers()
            return
        if not path.startswith(PREFIX + "/"):
            self.send_error(404, "Not under prefix")
            return
        rel = path[len(PREFIX):]
        fs = os.path.join(SITE_DIR, rel.lstrip("/"))
        if os.path.isdir(fs) and not rel.endswith("/"):
            loc = PREFIX + rel + "/" + (("?" + parsed.query) if parsed.query else "")
            self.send_response(301)
            self.send_header("Location", loc)
            self.end_headers()
            return
        self.path = rel + (("?" + parsed.query) if parsed.query else "")
        return super().do_GET()

    def send_error(self, code, message=None, explain=None):
        # Mirror GitHub Pages: serve 404.html for missing pages.
        if code == 404 and os.path.exists(os.path.join(SITE_DIR, "404.html")):
            body = open(os.path.join(SITE_DIR, "404.html"), "rb").read()
            self.send_response(404)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(body)
            return
        return super().send_error(code, message, explain)

    def guess_type(self, path):
        if path.endswith(".wasm"):
            return "application/wasm"
        if path.endswith(".js"):
            return "text/javascript"
        if path.endswith(".json"):
            return "application/json"
        if path.endswith(".ttf"):
            return "font/ttf"
        return super().guess_type(path)


if __name__ == "__main__":
    http.server.ThreadingHTTPServer.allow_reuse_address = True
    server = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Serving {SITE_DIR} at http://127.0.0.1:{PORT}{PREFIX}/", flush=True)
    server.serve_forever()
