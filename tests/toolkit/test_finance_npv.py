import pytest

from app.toolkit.finance import npv


def test_npv_typical() -> None:
    # Cash flow series: initial outlay -1000, then positive returns.
    cash = [-1000, 200, 300, 400, 500]
    rate = 0.10
    result = npv(cash, rate)
    # Expected value calculated manually:
    # -1000 + 200/1.1 + 300/1.1**2 + 400/1.1**3 + 500/1.1**4 ≈ 71.784
    assert result == pytest.approx(71.784, rel=1e-3)


def test_npv_edge_cases() -> None:
    # Empty cash flow list should yield 0.0
    assert npv([], 0.05) == 0.0
    # Zero discount rate should equal simple sum
    assert npv([100, 200, 300], 0.0) == 600.0
