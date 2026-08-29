from __future__ import annotations

import pandas as pd


def build_pnl_model(hospital_data: pd.DataFrame) -> pd.DataFrame:
    """Compute gross margin, operating cost, EBITDA, and EBITDA margin by hospital."""
    df = hospital_data.copy()

    df["total_staff_cost_lakh"] = df["doctor_cost_lakh"] + df["nurse_cost_lakh"] + df["admin_cost_lakh"]
    df["gross_profit_lakh"] = df["revenue_lakh"] - df["procurement_cost_lakh"]
    df["total_opex_lakh"] = (
        df["doctor_cost_lakh"]
        + df["nurse_cost_lakh"]
        + df["admin_cost_lakh"]
        + df["procurement_cost_lakh"]
        + df["utilities_lakh"]
        + df["rent_lakh"]
        + df["other_opex_lakh"]
    )
    df["ebitda_lakh"] = df["revenue_lakh"] - df["total_opex_lakh"]
    df["ebitda_margin_pct"] = (df["ebitda_lakh"] / df["revenue_lakh"]) * 100
    df["gross_margin_pct"] = (df["gross_profit_lakh"] / df["revenue_lakh"]) * 100
    df["staff_cost_pct_revenue"] = (df["total_staff_cost_lakh"] / df["revenue_lakh"]) * 100
    df["procurement_cost_pct_revenue"] = (df["procurement_cost_lakh"] / df["revenue_lakh"]) * 100

    return df.sort_values("ebitda_margin_pct", ascending=False).reset_index(drop=True)
