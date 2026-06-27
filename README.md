# Network Switch Patcher

A safe, CLI-driven tool for pushing quick fixes to known issues on Juniper and Cisco switches. It reduces operational costs by automating common remediation steps and preventing repeat outages.

## What it does

- Maintains a library of vendor-specific fixes for known issues
- Connects to switches via SSH and applies the appropriate commands
- Supports dry-run mode so you can review changes before applying them
- Verifies the fix was applied by checking the running configuration or status
- Includes a mock mode for testing without live devices

## Included fixes

- **cisco-err-disabled**: Recover err-disabled ports and enable error-disable recovery
- **cisco-bpdu-guard**: Enable BPDU guard on access ports to prevent loops
- **cisco-lldp-enable**: Enable LLDP globally and on interfaces
- **juniper-commit-confirm**: Wrap configuration changes with `commit confirmed`
- **juniper-lldp-enable**: Enable LLDP on all interfaces
- **juniper-mtu-jumbo**: Enable jumbo frames on all interfaces

## Quick start

```bash
pip install -r requirements.txt
python patcher.py --list
```

Apply a fix in mock mode:

```bash
python patcher.py --mock --fix cisco-err-disabled --target sw-core-01
```

Apply a fix to a real switch (dry-run first):

```bash
python patcher.py --fix cisco-err-disabled --target sw-core-01 --dry-run
python patcher.py --fix cisco-err-disabled --target sw-core-01
```

## Tests

```bash
python test.py
```

## CI/CD

This project includes a GitHub Actions workflow in `.github/workflows/ci.yml` that installs dependencies, runs the unit tests, lists available fixes, and applies a mock fix on every push and pull request.
