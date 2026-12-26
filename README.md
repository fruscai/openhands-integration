# OpenHands loopback health check

[Contributing](CONTRIBUTING.md) · [Security and privacy](SECURITY.md) · [Source history](https://github.com/fruscai/openhands-integration/commits/work/)

A small standalone Python health-check utility for an **existing** authorized OpenHands-compatible local HTTP ingress. This repository does not install or launch OpenHands or connect to a model.

## Quick start

Use Python 3 with the standard library; there are no third-party Python dependencies.

```sh
git clone https://github.com/fruscai/openhands-integration.git
cd openhands-integration
python3 -B -m unittest -v
python3 health.py --help
```

The three included local fixture tests cover exact loopback GET requests, non-followed redirects and invalid ports. This is not a live OpenHands integration test.

## Run against an authorized local service

Replace `PORT` with the actual local ingress port (an integer from 1 to 65535):

```sh
python3 health.py PORT
```

The utility sends fixed GETs to `127.0.0.1` on `/canvas`, `/server_info` and `/api/automation/health`. It reports JSON with the HTTP status and `ok` flag for each route; `ok` means HTTP 200. A connection failure yields a null status and false flag. The exit status is 0 if all routes returned 200, otherwise 1. Redirects are not followed; response body content is not collected.

## Source

- `health.py`: command-line entry point and loopback check.
- `test_health.py`: isolated fixture-based tests.

The check does not authenticate a service, prove model availability, or exercise real automation. No downloadable app or live receiver is supplied in this checkout.

## Interpreting the three results

[health.py](health.py) opens a separate connection for each route. The keys `canvas`, `agent` and `automation` correspond to `/canvas`, `/server_info` and `/api/automation/health`. [test_health.py](test_health.py) supplies local responses.

Run `python3 -B -m unittest test_health` without a running service. For a live check, use only an authorized local ingress. Exit 0 means all three responses were HTTP 200. Exit 1 means at least one check failed. An invalid port produces exit 2.

**Troubleshooting.** A numeric status means the server responded. A redirect is reported as received. A null status means there was no usable HTTP response. Check the listening port and protocol before diagnosing an individual route.

## Source status

**December 26, 2026.** All three local tests passed, including the redirect and invalid port cases. No running OpenHands deployment was required.

No GitHub release was published as of this check. Use the source history above to identify the revision you tested.
