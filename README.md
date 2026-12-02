# OpenHands loopback health check

Run `python3 -m unittest -v` for the local mock tests. Run `python3 health.py PORT` only for an existing authorized loopback ingress. The check issues three fixed GET requests, does not follow redirects, and reports status only.
