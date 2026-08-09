# PortKiller

SwiftBar/xbar menu-bar plugin: lists processes listening on TCP ports, click to kill
("port already in use"). Dev ports (3000, 5173, 8080, …) are starred and floated to the top.
Stdlib Python.

## Install (SwiftBar)
```bash
ln -sf "$PWD/portkiller.30s.py" \
  "$HOME/SUDARSHAN_CODE/sudarshan_repos/Config/AILaunchers/cockpit/plugins/portkiller.30s.py"
```
Then refresh SwiftBar (click it → Refresh, or wait 30s).

## Use
- 🔌 in the menu bar shows the count of listening ports.
- Click a port → SIGTERM the process.
- Submenu → Force kill (-9).

Preview output without the menu bar: `python3 portkiller.30s.py`
