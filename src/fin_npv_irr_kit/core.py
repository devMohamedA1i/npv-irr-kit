"""NPV, XNPV, IRR, XIRR, and payback period valuation toolkit."""

from __future__ import annotations

from datetime import date


def _to_date(value):
    if isinstance(value, date):
        return value
    return date.fromisoformat(str(value)[:10])


def npv(rate, cashflows):
    rate = float(rate)
    return round(sum(float(cf) / (1 + rate) ** t for t, cf in enumerate(cashflows or [])), 6)


def xnpv(rate, cashflows, dates):
    rate = float(rate)
    if len(cashflows) != len(dates) or not dates:
        raise ValueError("cashflows/dates must be aligned and non-empty")
    start = _to_date(dates[0])
    total = 0.0
    for amount, when in zip(cashflows, dates, strict=True):
        days = (_to_date(when) - start).days
        total += float(amount) / (1 + rate) ** (days / 365)
    return round(total, 6)


def _bisect_rate(fn, lo=-0.9999, hi=10.0, iterations=200):
    flo, fhi = fn(lo), fn(hi)
    if flo == 0:
        return lo
    if flo * fhi > 0:
        return None
    for _ in range(iterations):
        mid = (lo + hi) / 2
        fmid = fn(mid)
        if flo * fmid < 0:
            hi = mid
        else:
            lo = mid
            flo = fmid
    return (lo + hi) / 2


def irr(cashflows, guess=None):
    if not cashflows or len(cashflows) < 2:
        raise ValueError("IRR needs at least two cash flows")
    rate = _bisect_rate(lambda r: npv(r, cashflows))
    return round(rate, 10) if rate is not None else None


def xirr(cashflows, dates):
    if len(cashflows) != len(dates) or len(cashflows) < 2:
        raise ValueError("XIRR needs at least two dated cash flows")
    start = _to_date(dates[0])
    spans = [(_to_date(d) - start).days / 365 for d in dates]
    amounts = [float(c) for c in cashflows]

    def value_at(rate):
        return sum(amount / (1 + rate) ** days for amount, days in zip(amounts, spans, strict=True))

    rate = _bisect_rate(value_at)
    return round(rate, 10) if rate is not None else None


def payback_period(cashflows, rate=0.0):
    cumulative = 0.0
    for t, amount in enumerate(cashflows or []):
        discounted = float(amount) / (1 + float(rate)) ** t
        previous = cumulative
        cumulative += discounted
        if cumulative >= 0 and t > 0:
            needed = -previous / discounted if discounted else 0.0
            return round((t - 1) + needed, 6)
    return None


def discounted_payback(cashflows, rate):
    return payback_period(cashflows, rate=rate)
