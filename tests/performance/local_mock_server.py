from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse


HOST = "127.0.0.1"
PORT = 8080


class MockHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)

        if parsed.path == "/":
            body = b"<html><body>ST421_MOCK_HOME</body></html>"
            self._send_response(body, "text/html; charset=utf-8")
            return

        if parsed.path == "/search":
            query = parse_qs(parsed.query).get("q", [""])[0]
            body = (
                "ST421_MOCK_SEARCH\n" + query
            ).encode("utf-8")
            self._send_response(body, "text/plain; charset=utf-8")
            return

        self._send_response(b"NOT_FOUND", "text/plain; charset=utf-8", 404)

    def do_POST(self):
        self._send_response(b"METHOD_NOT_ALLOWED", "text/plain; charset=utf-8", 405)

    def do_PUT(self):
        self._send_response(b"METHOD_NOT_ALLOWED", "text/plain; charset=utf-8", 405)

    def do_PATCH(self):
        self._send_response(b"METHOD_NOT_ALLOWED", "text/plain; charset=utf-8", 405)

    def do_DELETE(self):
        self._send_response(b"METHOD_NOT_ALLOWED", "text/plain; charset=utf-8", 405)

    def _send_response(self, body, content_type, status=200):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        print("%s - %s" % (self.address_string(), format % args), flush=True)


if __name__ == "__main__":
    server = HTTPServer((HOST, PORT), MockHandler)
    print("ST421 local mock listening on http://127.0.0.1:8080", flush=True)
    server.serve_forever()
