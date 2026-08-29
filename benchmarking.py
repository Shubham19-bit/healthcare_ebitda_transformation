from __future__ import annotations

import pandas as pd


def benchmark_hospitals(pnl_results: pd.DataFrame) -> pd.DataFrame:
    """Compare hospitals across utilization, cost structure, and profitability metrics."""
    df = pnl_results.copy()

    df["revenue_per_patient_rs"] = (df["revenue_lakh"] * 100000 / df["patient_volume"]).round(0)
    df["staff_cost_per_patient_rs"] = (df["total_staff_cost_lakh"] * 100000 / df["patient_volume"]).round(0)
    df["procurement_cost_per_patient_rs"] = (df["procurement_cost_lakh"] * 100000 / df["patient_volume"]).round(0)

    benchmark_cols = [
        "hospital",
        "revenue_per_patient_rs",
        "occupancy_rate",
        "staff_cost_pct_revenue",
        "procurement_cost_pct_revenue",
        "ebitda_margin_pct",
    ]
    return df[benchmark_cols].sort_values("ebitda_margin_pct", ascending=False).reset_index(drop=True)


def calculate_network_benchmark(pnl_results: pd.DataFrame) -> dict:
    """Compute network-level benchmark metrics for context."""
    benchmark = {
        "network_avg_revenue_per_patient_rs": round(pnl_results["revenue_lakh"].sum() * 100000 / pnl_results["patient_volume"].sum(), 0),
        "network_avg_occupancy_rate": round(pnl_results["occupancy_rate"].mean(), 1),
        "network_avg_staff_cost_pct_revenue": round(pnl_results["staff_cost_pct_revenue"].mean(), 1),
        "network_avg_procurement_cost_pct_revenue": round(pnl_results["procurement_cost_pct_revenue"].mean(), 1),
        "network_avg_ebitda_margin_pct": round(pnl_results["ebitda_margin_pct"].mean(), 2),
    }
    return benchmark
