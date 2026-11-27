#!/usr/bin/env python3
"""Read HTTP status only from three fixed OpenHands routes on IPv4 loopback."""
import argparse
import http.client
import json

HOST = "127.0.0.1"
ROUTES = (
    ("canvas", "/canvas"),
    ("agent", "/server_info"),
    ("automation", "/api/automation/health"),
)


def check(port, timeout=3):
    if type(port) is not int or not 1 <= port <= 65535:
        raise ValueError("port must be an integer from 1 to 65535")
    results = {}
    for name, path in ROUTES:
        connection = http.client.HTTPConnection(HOST, port, timeout=timeout)
        try:
            connection.request("GET", path, headers={"Connection": "close"})
            with connection.getresponse() as response:
                results[name] = {"http_status": response.status, "ok": response.status == 200}
        except (OSError, http.client.HTTPException):
            results[name] = {"http_status": None, "ok": False}
        finally:
            connection.close()
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("port", type=int, help="HTTP ingress port on 127.0.0.1")
    args = parser.parse_args()
    try:
        results = check(args.port)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(results))
    return 0 if all(result["ok"] for result in results.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
