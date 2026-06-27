MOCK_RESPONSES = {
    "cisco": {
        "errdisable recovery cause all": "errdisable recovery cause all",
        "errdisable recovery interval 300": "errdisable recovery interval 300",
        "show errdisable recovery": "ErrDisable Reason    Timer Status\n-----------------    -------------\narp-inspection       Enabled",
        "spanning-tree portfast bpduguard default": "spanning-tree portfast bpduguard default",
        "show spanning-tree summary": "BPDU Guard is enabled",
        "lldp run": "lldp run",
        "show lldp": "Global LLDP Information:\n    Status: ACTIVE",
    },
    "juniper": {
        "configure": "Entering configuration mode",
        "set protocols lldp interface all": "set protocols lldp interface all",
        "set interfaces all mtu 9192": "set interfaces all mtu 9192",
        "commit confirmed": "commit complete",
        "show configuration protocols lldp": "protocols { lldp { interface all; } }",
        "show configuration interfaces": "interfaces { ge-0/0/0 { mtu 9192; } }",
    },
}


def mock_run_ssh_commands(host, username, password, commands, vendor, timeout=10):
    responses = MOCK_RESPONSES.get(vendor.lower(), {})
    output = []
    for cmd in commands:
        output.append(f"{host}# {cmd}")
        output.append(responses.get(cmd, f"Mock output for: {cmd}"))
    return "\n".join(output)
