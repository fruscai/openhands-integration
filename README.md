# OpenHands integration

## Purpose

A read-only monitor for an existing OpenHands HTTP ingress on the same computer. It does not launch or stop OpenHands, invoke an agent, send fixture commands, move a cursor, or run a model. This repository contains only the small monitor and its local mock tests, not OpenHands itself.

## Start

Python 3.8+ standard library; no dependencies to install.

```sh
python3 -m unittest -v
python3 health.py PORT
```

Substitute the HTTP ingress port of an already-running loopback service. On ingress setups where Canvas is served only at another path, the fixed monitor reports the route failure; it does not guess or follow redirects.

## Verified usage

The allowlist is GET `http://127.0.0.1:PORT/canvas`, GET `/server_info`, and GET `/api/automation/health`. The monitor does not follow redirects or read response bodies. HTTP 200 is healthy for this narrow test; other statuses and transport failures are reported separately. This does not verify application identity, content, agent behavior, or model readiness.

An earlier isolated Linux bootstrap recorded HTTP 200 from the Canvas, Agent Server, and Automation components (Canvas 1.46.0, Agent 1.64.1, Automation 1.36.0). No earlier raw logs or installed code are included. The checks in this checkout use a loopback mock, not the installed services.

## Handoff

The independent workspace test remains gated. Once two writable, approved, filesystem-isolated environments are available, mount only each lane's own synthetic fixture and state, use distinct loopback ports, and confirm each instance returns only its own marker via documented routes. Stop only the first instance; verify it no longer responds and the second still serves its own marker. Separate directories under the same user are not a filesystem boundary: the installed Agent Server file API can accept absolute paths. The prior read-only probe could not create disposable fixtures and did not run this acceptance test.

No live accounts, credentials, vendor code, datasets, captures, or dispatch logs belong in this repository.
