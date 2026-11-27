from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread
from unittest import TestCase

from health import HOST, check


@contextmanager
def fixture(statuses):
    received = []

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            received.append((self.command, self.path, self.client_address[0]))
            status = statuses.get(self.path, 404)
            self.send_response(status)
            if status == 302:
                self.send_header("Location", "/not-an-allowed-route")
            self.end_headers()

        def log_message(self, *_):
            pass

    with HTTPServer((HOST, 0), Handler) as server:
        worker = Thread(target=server.serve_forever, daemon=True)
        worker.start()
        try:
            yield server.server_port, received
        finally:
            server.shutdown()
            worker.join()


class Health(TestCase):
    paths = ("/canvas", "/server_info", "/api/automation/health")

    def test_healthy_routes_are_exact_loopback_gets(self):
        with fixture(dict.fromkeys(self.paths, 200)) as (port, requests):
            self.assertEqual(
                check(port),
                {key: {"http_status": 200, "ok": True} for key in ("canvas", "agent", "automation")},
            )
        self.assertEqual(requests, [("GET", path, "127.0.0.1") for path in self.paths])

    def test_redirect_not_followed_and_later_checks_continue(self):
        with fixture(dict(zip(self.paths, (302, 503, 200)))) as (port, requests):
            results = check(port)
        self.assertEqual([result["ok"] for result in results.values()], [False, False, True])
        self.assertEqual([result["http_status"] for result in results.values()], [302, 503, 200])
        self.assertEqual([path for _, path, _ in requests], list(self.paths))

    def test_invalid_port_rejected_before_transport(self):
        for port in (0, 65536, True, "1234"):
            with self.subTest(port=port), self.assertRaises(ValueError):
                check(port)
