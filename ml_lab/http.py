"""Provide a loopback diagnostic transport for the synthetic predictor."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def make_server(scorer, port):
    class Api(BaseHTTPRequestHandler):
        def respond(self, status, payload):
            data = json.dumps(payload).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            if self.path != "/health":
                return self.respond(404, {"error": "unknown route"})
            model = scorer.registry.active()
            return self.respond(200, {"version": model["id"], "schema": model["schema"]})

        def do_POST(self):
            if self.path != "/predict":
                return self.respond(404, {"error": "unknown route"})
            try:
                length = int(self.headers.get("Content-Length", 0))
                if not 0 < length <= 4096:
                    raise ValueError("Invalid input length.")
                payload = json.loads(self.rfile.read(length))
                return self.respond(200, scorer.predict(payload["schema"], payload["features"]))
            except (ValueError, KeyError, TypeError) as error:
                return self.respond(400, {"error": str(error)})

    return ThreadingHTTPServer(("127.0.0.1", port), Api)
