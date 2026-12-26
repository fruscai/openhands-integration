# Contributing to OpenHands loopback health check

Exercise response handling in `test_health.py` before using a running service. Report the status code and expected exit behavior. Keep authorization headers and response bodies out of public reports.

From the repository root, run the following check in a POSIX shell.

```sh
python3 -B -m unittest test_health
```

## What to include in a change

Test a redirect alongside two successful responses. Assert both the returned status and the overall failure result. Keep all fixtures on loopback.

Include the revision you tested and the first failing step. See [setup and troubleshooting](README.md) and [security guidance](SECURITY.md).
