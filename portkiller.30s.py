#!/usr/bin/env python3
# <xbar.title>PortKiller</xbar.title>
# <xbar.version>1.0</xbar.version>
# <xbar.author>Sudarshan</xbar.author>
# <xbar.desc>Menu-bar list of listening TCP ports; click to kill the process ("port already in use").</xbar.desc>
# <xbar.dependencies>python3</xbar.dependencies>
"""
PortKiller — SwiftBar/xbar plugin.

Lists processes listening on TCP ports. Click a port to SIGTERM it; use the submenu
for Force kill (-9). Common dev ports are surfaced at the top.

Install (SwiftBar): symlink into your plugin dir, then refresh SwiftBar:
  ln -s "$PWD/portkiller.30s.py" \\
    "$HOME/SUDARSHAN_CODE/sudarshan_repos/Config/AILaunchers/cockpit/plugins/portkiller.30s.py"
  chmod +x portkiller.30s.py

Run standalone to preview the exact menu output:  python3 portkiller.30s.py
"""
import re
import subprocess

DEV_PORTS = {3000, 3001, 4200, 5000, 5173, 5432, 6379, 8000, 8080, 8081, 8443, 9000, 27017}
KILL = "/bin/kill"


def listening() -> list:
    try:
        out = subprocess.run(["lsof", "-nP", "-iTCP", "-sTCP:LISTEN"],
                             capture_output=True, text=True, timeout=10).stdout
    except (OSError, subprocess.TimeoutExpired):
        return []
    seen, rows = set(), []
    for line in out.splitlines()[1:]:
        parts = line.split()
        if len(parts) < 9:
            continue
        cmd, pid, name = parts[0], parts[1], parts[-2]
        m = re.search(r':(\d+)$', name)
        if not m:
            continue
        port = int(m.group(1))
        key = (pid, port)
        if key in seen:
            continue
        seen.add(key)
        rows.append({"cmd": cmd, "pid": pid, "port": port})
    rows.sort(key=lambda r: (r["port"] not in DEV_PORTS, r["port"]))
    return rows


def emit(rows: list):
    print(f"🔌 {len(rows)}")
    print("---")
    if not rows:
        print("No listening TCP ports")
        return
    for r in rows:
        star = "⭐ " if r["port"] in DEV_PORTS else ""
        label = f"{star}:{r['port']}  {r['cmd']} ({r['pid']})"
        # top-level click = SIGTERM + refresh
        print(f"{label} | shell={KILL} param1={r['pid']} terminal=false refresh=true")
        # submenu: force kill
        print(f"-- Force kill -9 :{r['port']} | shell={KILL} param1=-9 param2={r['pid']} terminal=false refresh=true")
        print(f"-- {r['cmd']} · pid {r['pid']} · port {r['port']} | color=#8a8fa8")
    print("---")
    print("About PortKiller")
    print("-- Version: 1.0")
    print("-- Author: Sudarshan Chaudhari")
    print("-- Company: SudarshanTechLabs")
    print("-- © 2026 SudarshanTechLabs. All rights reserved.")
    print("-- sunny.sudarshan@gmail.com | href=mailto:sunny.sudarshan@gmail.com")
    print("Refresh | refresh=true")


if __name__ == "__main__":
    emit(listening())
