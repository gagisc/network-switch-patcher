FIXES = {
    "cisco-err-disabled": {
        "name": "Recover err-disabled ports",
        "vendors": ["cisco"],
        "commands": [
            "errdisable recovery cause all",
            "errdisable recovery interval 300",
        ],
        "verify": "show errdisable recovery",
        "description": "Enable automatic recovery for err-disabled ports.",
    },
    "cisco-bpdu-guard": {
        "name": "Enable BPDU guard on access ports",
        "vendors": ["cisco"],
        "commands": [
            "spanning-tree portfast bpduguard default",
        ],
        "verify": "show spanning-tree summary",
        "description": "Globally enable BPDU guard on PortFast ports to prevent loops.",
    },
    "cisco-lldp-enable": {
        "name": "Enable LLDP globally",
        "vendors": ["cisco"],
        "commands": [
            "lldp run",
        ],
        "verify": "show lldp",
        "description": "Enable LLDP globally on the switch.",
    },
    "juniper-lldp-enable": {
        "name": "Enable LLDP on all interfaces",
        "vendors": ["juniper"],
        "commands": [
            "set protocols lldp interface all",
        ],
        "verify": "show configuration protocols lldp",
        "description": "Enable LLDP on all interfaces with commit confirmed.",
    },
    "juniper-mtu-jumbo": {
        "name": "Enable jumbo frames on all interfaces",
        "vendors": ["juniper"],
        "commands": [
            "set interfaces all mtu 9192",
        ],
        "verify": "show configuration interfaces",
        "description": "Set MTU to 9192 on all interfaces.",
    },
}


def list_fixes():
    return {id: {"name": f["name"], "vendors": f["vendors"], "description": f["description"]} for id, f in FIXES.items()}


def get_fix(fix_id):
    return FIXES.get(fix_id)


def fix_supported_for_vendor(fix_id, vendor):
    fix = get_fix(fix_id)
    if not fix:
        return False
    return vendor.lower() in [v.lower() for v in fix["vendors"]]
