<h1 align="center">PortKiller</h1>

<p align="center">Lists processes listening on TCP ports</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

Lists processes listening on TCP ports. Click a port to SIGTERM it; use the submenu for Force kill (-9). Common dev ports are surfaced at the top. Install (SwiftBar): symlink into your plugin dir, then refresh SwiftBar: ln -s "$PWD/portkiller.30s.py" \ "$HOME/SUDARSHAN_CODE/sudarshan_repos/Config/AILaunchers/cockpit/plugins/portkiller.30s.py" chmod +x portkiller.30s.py Run standalone to preview the exact menu output:  python3 portkiller.30s.py

## Screenshot

<!-- Add a screenshot at docs/screenshot.png, then uncomment:
<p align="center"><img src="docs/screenshot.png" alt="PortKiller screenshot" width="640"></p>
-->
_Screenshot coming soon._

## Installation

Requires [SwiftBar](https://github.com/swiftbar/SwiftBar) (or xbar). Clone the repo, symlink the plugin into your SwiftBar plugins folder, then refresh SwiftBar.

```bash
git clone https://github.com/SUDARSHANCHAUDHARI/PortKiller.git
# use your SwiftBar plugins folder (set in SwiftBar → Preferences)
ln -sf "$PWD/PortKiller/portkiller.30s.py" "$HOME/Library/Application Support/SwiftBar/Plugins/portkiller.30s.py"
```

## Requirements

- SwiftBar or xbar (to run as a menu-bar plugin)

## Tools catalog

Part of the private [SudarshanTechLabs Tools Catalog](https://github.com/SUDARSHANCHAUDHARI/ToolsCatalog), which tracks related utilities and portfolio readiness.

## About

**PortKiller** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).
