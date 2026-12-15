# fin-npv-irr-kit

Cash-flow valuation toolkit computing NPV, XNPV, IRR, XIRR (bisection), and undiscounted/discounted payback periods. A Python package for fintech, ledgers, pricing, and risk mathematics that runs locally, with a test suite designed to pass completely offline.

## Problem

Valuation answers must agree across methods: NPV at IRR is zero, XIRR annualizes uneven dates correctly. This kit implements all five consistently.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Value a cash-flow series:

```bash
fin-npv-irr-kit --cashflows "[-1000,600,600]" --rate 0.1 --json
```

3. With dates for XIRR:

```bash
fin-npv-irr-kit --cashflows "[-1000,600,600]" --dates '["2026-01-01","2027-01-01","2028-01-01"]'
```

## Architecture

IRR/XIRR bisect the rate in (−99.99%, 1000%] — `None` when no sign change brackets a root. XNPV/XIRR discount by exact days/365 from the first date. Payback interpolates linearly inside the crossing year.

## Usage

```python
from fin_npv_irr_kit import irr, npv

rate = irr([-1000, 600, 600])
print(rate, npv(rate, [-1000, 600, 600]))
```

CLI flags: required `--cashflows JSON`, `--dates JSON`, `--rate`, and `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
