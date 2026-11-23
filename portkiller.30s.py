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
import os
import re
import signal
import subprocess
import sys

DEV_PORTS = {3000, 3001, 4200, 5000, 5173, 5432, 6379, 8000, 8080, 8081, 8443, 9000, 27017}
LSOF = "/usr/sbin/lsof"
SELF = os.path.abspath(__file__)


def listening():
    """Rows of listening sockets, or None if lsof could not run."""
    try:
        out = subprocess.run([LSOF, "-nP", "-iTCP", "-sTCP:LISTEN"],
                             capture_output=True, text=True, timeout=10).stdout
    except (OSError, subprocess.TimeoutExpired):
        return None
    seen, rows = set(), []
    for line in out.splitlines()[1:]:
        parts = line.split()
        if len(parts) < 9:
            continue
        cmd, pid, name = parts[0], parts[1], parts[-2]
        if not pid.isdigit() or int(pid) <= 1 or int(pid) == os.getpid():
            continue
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


def menu_text(text: str) -> str:
    """Process names come from other programs; keep them from adding SwiftBar params."""
    return text.replace("|", "/")


def param(value: str) -> str:
    return f'"{value}"' if any(c.isspace() for c in value) else value


def kill(sig_name: str, pid: str, port: str) -> int:
    """Kill pid only if it still listens on port (the menu can be up to 30s stale)."""
    rows = listening() or []
    if not any(r["pid"] == pid and str(r["port"]) == port for r in rows):
        print(f"pid {pid} no longer listens on :{port}; not killed", file=sys.stderr)
        return 1
    try:
        os.kill(int(pid), signal.SIGKILL if sig_name == "kill" else signal.SIGTERM)
    except OSError as e:
        print(f"kill {pid} failed: {e}", file=sys.stderr)
        return 1
    return 0


def emit(rows):
    if rows is None:
        print("🔌 ?")
        print("---")
        print(f"Could not run {LSOF}")
        print("Refresh | refresh=true")
        return
    print(f"🔌 {len(rows)}")
    print("---")
    if not rows:
        print("No listening TCP ports")
        return
    for r in rows:
        star = "⭐ " if r["port"] in DEV_PORTS else ""
        cmd = menu_text(r["cmd"])
        label = f"{star}:{r['port']}  {cmd} ({r['pid']})"
        action = f"shell={param(sys.executable)} param1={param(SELF)}"
        target = f"param3={r['pid']} param4={r['port']} terminal=false refresh=true"
        # top-level click = SIGTERM + refresh (re-checked against lsof before killing)
        print(f"{label} | {action} param2=term {target}")
        # submenu: force kill
        print(f"-- Force kill -9 :{r['port']} | {action} param2=kill {target}")
        print(f"-- {cmd} · pid {r['pid']} · port {r['port']} | color=#8a8fa8")
    print("---")
    print("About PortKiller")
    print("-- Version: 1.0")
    print("-- Author: Sudarshan Chaudhari")
    print("-- Company: SudarshanTechLabs")
    print("-- © 2026 SudarshanTechLabs. All rights reserved.")
    print("-- sunny.sudarshan@gmail.com | href=mailto:sunny.sudarshan@gmail.com")
    print("Refresh | refresh=true")


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] in ("term", "kill"):
        sys.exit(kill(*sys.argv[1:]))
    emit(listening())
