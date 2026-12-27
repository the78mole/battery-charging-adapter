# Battery Charging Adapter

> 🇩🇪 Deutsche Fassung: [README_de.md](README_de.md)

[![Build](https://github.com/the78mole/battery-charging-adapter/actions/workflows/build.yml/badge.svg?branch=main)](https://github.com/the78mole/battery-charging-adapter/actions/workflows/build.yml)
[![Release](https://img.shields.io/github/v/release/the78mole/battery-charging-adapter?label=release)](https://github.com/the78mole/battery-charging-adapter/releases/latest)
[![GitHub Pages](https://img.shields.io/github/deployments/the78mole/battery-charging-adapter/github-pages?label=pages)](https://the78mole.github.io/battery-charging-adapter/)
[![License: MIT](https://img.shields.io/github/license/the78mole/battery-charging-adapter)](LICENSE)
[![Renovate](https://img.shields.io/badge/renovate-enabled-brightgreen.svg)](https://renovatebot.com)

Simple boards to charge and measure several AAA, AA and 18650 cells with an RC
charger. They are made for the iCharger X12 and are meant to work with the X6 as
well. A simple web UI is planned that shows current values and charts of the
charger and offers its USB controls.

**Status:** The first [boards](hardware/README.md) with a printable shell are
designed, but not built and tested yet. There is no software yet. The
[requirements](https://the78mole.github.io/battery-charging-adapter/requirements/)
describe what is planned.

## Layout

| Path | Content |
| --- | --- |
| [`hardware`](hardware/README.md) | KiCad projects, one directory per board |
| [`req`](req/README.md) | Requirements as StrictDoc documents |
| [`tools/export_hardware.py`](tools/export_hardware.py) | Checks the boards and exports the production files |
| [`tools/build_site.py`](tools/build_site.py) | Builds the overview page for GitHub Pages |
| [`tests`](tests) | Python tests for the tools |

A service on a Raspberry Pi will read the chargers over USB, store the values and
deliver the web UI. It gets its own directory here. The USB part comes from
[the78mole/icharger](https://github.com/the78mole/icharger).

## Versions and releases

Every push to `main` results in a new version. The workflow
[`Build`](.github/workflows/build.yml) computes it with
[`paulhatch/semantic-version`](https://github.com/PaulHatch/semantic-version)
from the commit messages since the last tag:

| Commit message | Effect | Example |
| --- | --- | --- |
| contains `!:` or `BREAKING CHANGE:` | first number | 1.4.2 becomes 2.0.0 |
| contains `feat:` or `feat(scope):` | middle number | 1.4.2 becomes 1.5.0 |
| anything else | last number | 1.4.2 becomes 1.4.3 |

The workflow sets the tag `v<version>`, creates a release and republishes
GitHub Pages:

- **Release:** `<board>-<version>.zip` with the production files of every board
  and `Battery-Charging-Adapter-Requirements-v<version>.html` (requirements in
  one file).
- **GitHub Pages:** the
  [overview page](https://the78mole.github.io/battery-charging-adapter/) with
  requirements, test report and coverage.

For a pull request the workflow builds everything but publishes nothing. The
overview page is attached to the run as artifact `site`, the production files as
`hardware`.

## Contributing

Bug reports, feature requests and pull requests are welcome.
[CONTRIBUTING.md](CONTRIBUTING.md) describes the workflow, the development
environment and the checklist for pull requests. Please report security
vulnerabilities and dangerous errors in a board as described in
[SECURITY.md](SECURITY.md).

## License

Battery Charging Adapter is licensed under the [MIT License](LICENSE).
