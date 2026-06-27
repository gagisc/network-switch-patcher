def run_ssh_commands(host, username, password, commands, vendor, timeout=10):
    try:
        import paramiko
    except ImportError:
        raise RuntimeError("paramiko is not installed; use --mock for testing")

    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(host, username=username, password=password, timeout=timeout)

    shell = client.invoke_shell()
    output = b""
    for cmd in commands:
        shell.send(cmd + "\n")
        # Wait briefly for output
        import time
        time.sleep(0.5)
        while shell.recv_ready():
            output += shell.recv(4096)
            time.sleep(0.1)
    client.close()
    return output.decode("utf-8", errors="ignore")
