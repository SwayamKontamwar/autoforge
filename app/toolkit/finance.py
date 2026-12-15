"""Financial utilities.

Provides functions for common financial calculations. Currently includes:

- ``compound_interest``: Compute future value of a principal amount with
  compound interest applied at a fixed rate per period.
- ``monthly_payment``: Compute the fixed monthly payment for a loan given
  principal, annual interest rate, and term in years.
- ``present_value``: Discount a future amount back to its present value.
- ``npv``: Compute the net present value of a series of cash flows.
"""

from __future__ import annotations

from typing import Sequence, Union

Number = Union[int, float]


def compound_interest(principal: Number, rate: Number, periods: int) -> float:
    """Return the future value of *principal* after *periods* compounding periods
    at a per‑period *rate*.

    The calculation follows ``principal * (1 + rate) ** periods``.  Zero periods
    or a zero rate leaves the principal unchanged.  The result is always a
    ``float``.
    """
    if periods == 0 or rate == 0:
        return float(principal)
    return float(principal * ((1 + rate) ** periods))


def monthly_payment(principal: Number, annual_rate: Number, years: int) -> float:
    """Return the fixed monthly payment required to amortise *principal* over
    *years* years at *annual_rate*.

    The formula uses the standard annuity payment calculation.  If the annual
    rate is zero the payment is simply ``principal / (years * 12)``.
    """
    months = years * 12
    if annual_rate == 0:
        return float(principal) / months
    monthly_rate = annual_rate / 12
    denominator = 1 - (1 + monthly_rate) ** -months
    return float(principal * monthly_rate / denominator)


def present_value(future_amount: Number, rate: Number, periods: int) -> float:
    """Discount *future_amount* back to its present value using *rate* per period.

    The calculation follows ``future_amount / (1 + rate) ** periods``.  A zero
    rate returns the future amount unchanged.
    """
    if rate == 0:
        return float(future_amount)
    return float(future_amount / ((1 + rate) ** periods))


def npv(cash_flows: Sequence[Number], discount_rate: Number) -> float:
    """Compute the Net Present Value (NPV) of *cash_flows*.

    ``cash_flows`` is an ordered sequence where the first element represents the
    cash flow at time ``t = 0`` (not discounted).  Each subsequent cash flow is
    discounted by ``(1 + discount_rate) ** t`` where ``t`` is its index in the
    sequence.

    An empty *cash_flows* sequence yields ``0.0``.  A ``discount_rate`` of zero
    returns the simple sum of the cash flows.
    """
    if not cash_flows:
        return 0.0
    if discount_rate == 0:
        return float(sum(cash_flows))
    total = 0.0
    for t, cf in enumerate(cash_flows):
        total += cf / ((1 + discount_rate) ** t)
    return total
