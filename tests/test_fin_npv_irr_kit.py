import json

from fin_npv_irr_kit import irr, npv, payback_period, xirr, xnpv
from fin_npv_irr_kit.cli import main


def test_npv_irr_inverse():
    flows = [-1000, 600, 600]
    rate = irr(flows)
    assert rate is not None and abs(rate - 0.1307) < 0.001
    assert abs(npv(rate, flows)) < 0.01
    assert npv(0.0, flows) == 200.0


def test_xnpv_xirr_and_payback():
    dates = ["2026-01-01", "2027-01-01", "2028-01-01"]
    flows = [-1000, 600, 600]
    assert abs(xirr(flows, dates) - irr(flows)) < 0.02
    assert xnpv(0.1, [100], ["2026-01-01"]) == 100.0
    assert payback_period([-100, 60, 60]) == 1.666667


def test_cli(capsys):
    assert main(["--cashflows", "[-1000, 600, 600]", "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["payback"] == 1.666667
