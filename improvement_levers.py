from __future__ import annotations

import pandas as pd


def estimate_improvement_opportunities(pnl_results: pd.DataFrame) -> pd.DataFrame:
    """Model EBITDA improvement from utilization, procurement, staff productivity, and pricing changes."""
    df = pnl_results.copy()
    base_ebitda = df["ebitda_lakh"].sum()
    base_revenue = df["revenue_lakh"].sum()

    occupancy_uplift = df["revenue_lakh"] * 0.025
    procurement_savings = df["procurement_cost_lakh"] * 0.08
    staff_savings = df["total_staff_cost_lakh"] * 0.06
    pricing_uplift = df["revenue_lakh"] * 0.015

    occupancy_bps = (occupancy_uplift.sum() / base_revenue) * 10000
    procurement_bps = (procurement_savings.sum() / base_revenue) * 10000
    staff_bps = (staff_savings.sum() / base_revenue) * 10000
    pricing_bps = (pricing_uplift.sum() / base_revenue) * 10000

    total_improvement_lakh = occupancy_uplift.sum() + procurement_savings.sum() + staff_savings.sum() + pricing_uplift.sum()
    total_bps = (total_improvement_lakh / base_revenue) * 10000

    rows = [
        {
            "lever": "Occupancy & utilization",
            "impact_lakh": round(occupancy_uplift.sum(), 1),
            "impact_bps": round(occupancy_bps, 1),
        },
        {
            "lever": "Procurement cost reduction",
            "impact_lakh": round(procurement_savings.sum(), 1),
            "impact_bps": round(procurement_bps, 1),
        },
        {
            "lever": "Staff productivity improvement",
            "impact_lakh": round(staff_savings.sum(), 1),
            "impact_bps": round(staff_bps, 1),
        },
        {
            "lever": "Pricing & revenue mix",
            "impact_lakh": round(pricing_uplift.sum(), 1),
            "impact_bps": round(pricing_bps, 1),
        },
        {
            "lever": "Total EBITDA improvement",
            "impact_lakh": round(total_improvement_lakh, 1),
            "impact_bps": round(total_bps, 1),
        },
    ]

    return pd.DataFrame(rows)


def build_ebitda_bridge(pnl_results: pd.DataFrame) -> pd.DataFrame:
    """Construct a waterfall-style EBITDA bridge from baseline to improved EBITDA."""
    base_ebitda = pnl_results["ebitda_lakh"].sum()
    occupancy_uplift = pnl_results["revenue_lakh"].sum() * 0.025
    procurement_savings = pnl_results["procurement_cost_lakh"].sum() * 0.08
    staff_savings = pnl_results["total_staff_cost_lakh"].sum() * 0.06
    pricing_uplift = pnl_results["revenue_lakh"].sum() * 0.015
    improved_ebitda = base_ebitda + occupancy_uplift + procurement_savings + staff_savings + pricing_uplift

    bridge = [
        {"bridge_item": "Baseline EBITDA", "lakh": round(base_ebitda, 1)},
        {"bridge_item": "Occupancy & utilization uplift", "lakh": round(occupancy_uplift, 1)},
        {"bridge_item": "Procurement savings", "lakh": round(procurement_savings, 1)},
        {"bridge_item": "Staff productivity savings", "lakh": round(staff_savings, 1)},
        {"bridge_item": "Pricing / mix uplift", "lakh": round(pricing_uplift, 1)},
        {"bridge_item": "Improved EBITDA", "lakh": round(improved_ebitda, 1)},
    ]
    return pd.DataFrame(bridge)
