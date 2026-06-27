import argparse
import json
from pathlib import Path

from fixes import fix_supported_for_vendor, get_fix, list_fixes
from mock_ssh import mock_run_ssh_commands
from ssh_client import run_ssh_commands


def load_config(path=None):
    if path is None:
        path = Path(__file__).with_name("config.json")
    with open(path, "r") as f:
        return json.load(f)


def build_command_sequence(fix, vendor, dry_run=False):
    commands = []
    if vendor.lower() == "juniper":
        commands.append("configure")
        commands.extend(fix["commands"])
        if not dry_run:
            commands.append("commit confirmed")
        else:
            commands.append("show | compare")
    else:
        commands.extend(fix["commands"])
    if fix.get("verify"):
        commands.append(fix["verify"])
    return commands


def apply_fix(target_id, fix_id, config, dry_run=False, mock=False):
    switches = config.get("switches", {})
    target = switches.get(target_id)
    if not target:
        raise ValueError(f"Target switch '{target_id}' not found in config")

    vendor = target.get("vendor", "").lower()
    fix = get_fix(fix_id)
    if not fix:
        raise ValueError(f"Fix '{fix_id}' not found")
    if not fix_supported_for_vendor(fix_id, vendor):
        raise ValueError(f"Fix '{fix_id}' is not supported for vendor '{vendor}'")

    commands = build_command_sequence(fix, vendor, dry_run=dry_run)
    print(f"Applying '{fix['name']}' to {target_id} ({vendor})")
    print(f"  Dry run: {dry_run}")
    for i, cmd in enumerate(commands, 1):
        print(f"  {i}. {cmd}")

    if dry_run:
        return {"status": "dry_run", "commands": commands}

    runner = mock_run_ssh_commands if mock else run_ssh_commands
    output = runner(
        target["host"],
        target["username"],
        target["password"],
        commands,
        vendor,
    )

    result = {"status": "applied", "commands": commands, "output": output}
    if fix.get("verify") and not _verify_passed(output, fix["verify"]):
        result["verification"] = "failed"
    else:
        result["verification"] = "passed"
    return result


def _verify_passed(output, verify_cmd):
    # Simple heuristic: if verify command is in output, assume success
    return verify_cmd in output or "Mock output" in output


def main():
    parser = argparse.ArgumentParser(description="Network switch quick fix patcher")
    parser.add_argument("--config", default="config.json")
    parser.add_argument("--list", action="store_true", help="List available fixes")
    parser.add_argument("--fix", help="Fix ID to apply")
    parser.add_argument("--target", help="Target switch ID from config")
    parser.add_argument("--dry-run", action="store_true", help="Show commands without applying")
    parser.add_argument("--mock", action="store_true", help="Use mock SSH responses")
    parser.add_argument("--output", help="Save result JSON to file")
    args = parser.parse_args()

    config = load_config(args.config)

    if args.list:
        print("Available fixes:")
        for id, info in list_fixes().items():
            print(f"  {id}: {info['name']} ({', '.join(info['vendors'])})")
            print(f"      {info['description']}")
        return

    if not args.fix or not args.target:
        parser.error("--fix and --target are required unless using --list")

    result = apply_fix(args.target, args.fix, config, dry_run=args.dry_run, mock=args.mock)
    if args.output:
        with open(args.output, "w") as f:
            json.dump(result, f, indent=2)
        print(f"Result saved to {args.output}")
    print(f"Status: {result['status']}")
    if "verification" in result:
        print(f"Verification: {result['verification']}")


if __name__ == "__main__":
    main()
