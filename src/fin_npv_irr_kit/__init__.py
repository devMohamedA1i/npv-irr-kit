"""NPV/IRR/XIRR valuation toolkit."""

from .core import discounted_payback, irr, npv, payback_period, xirr, xnpv

__version__ = "0.1.0"
__all__ = ["discounted_payback", "irr", "npv", "payback_period", "xirr", "xnpv"]
