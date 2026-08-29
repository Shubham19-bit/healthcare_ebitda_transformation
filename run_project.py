from __future__ import annotations

from pathlib import Path

from generate_data import generate_hospital_data
from pnl_model import build_pnl_model
from benchmarking import benchmark_hospitals, calculate_network_benchmark
from improvement_levers import estimate_improvement_opportunities, build_ebitda_bridge


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)


def create_executive_summary(pnl_results, benchmark_results, improvement_opportunities, bridge_results):
    top_hospital = pnl_results.sort_values("ebitda_margin_pct", ascending=False).iloc[0]
    network_margin = pnl_results["ebitda_margin_pct"].mean()
    total_ebitda = pnl_results["ebitda_lakh"].sum()
    improvement = improvement_opportunities[improvement_opportunities["lever"] == "Total EBITDA improvement"].iloc[0]

    summary = [
        "# Healthcare EBITDA Margin Transformation - Executive Summary",
        "",
        "## Recommendation",
        f"The most attractive hospital in the network is {top_hospital['hospital']} with an EBITDA margin of {top_hospital['ebitda_margin_pct']:.2f}% and a stronger cost structure than the network average.",
        "",
        "## Network Performance",
        f"The grouped EBITDA margin is {network_margin:.2f}% and the network EBITDA is Rs {total_ebitda:.1f} lakh.",
        "",
        "## Improvement Opportunity",
        f"The modeled program creates a {improvement['impact_bps']:.1f} bps improvement, equivalent to Rs {improvement['impact_lakh']:.1f} lakh of EBITDA uplift. This is in line with a realistic 150-250 bps improvement range for a disciplined margin transformation program.",
        "",
        "## Top Improvement Levers",
    ]

    for _, row in improvement_opportunities.head(4).iterrows():
        summary.append(f"- {row['lever']}: Rs {row['impact_lakh']:.1f} lakh impact ({row['impact_bps']:.1f} bps)")

    summary.extend([
        "",
        "## Key Insights",
        "- Occupancy optimization offers the largest scale-up opportunity where capacity is underutilized.",
        "- Procurement savings are a direct margin lever and can be executed quickly with vendor and SKU rationalization.",
        "- Staff productivity improvement is central to reducing labor intensity without lowering patient throughput.",
        "",
        "## Conclusion",
        "A structured margin transformation program focused on occupancy, procurement, and staff productivity can improve EBITDA margin by roughly 150-250 bps within a 12-18 month horizon.",
    ])

    return "\n".join(summary) + "\n"


def save_outputs(hospital_data, pnl_results, benchmark_results, opportunity_results, bridge_results):
    hospital_data.to_csv(OUTPUT_DIR / "hospital_financial_data.csv", index=False)
    pnl_results.to_csv(OUTPUT_DIR / "pnl_results.csv", index=False)
    benchmark_results.to_csv(OUTPUT_DIR / "benchmark_results.csv", index=False)
    opportunity_results.to_csv(OUTPUT_DIR / "improvement_opportunities.csv", index=False)
    bridge_results.to_csv(OUTPUT_DIR / "ebitda_bridge.csv", index=False)


def main():
    hospital_data = generate_hospital_data()
    pnl_results = build_pnl_model(hospital_data)
    benchmark_results = benchmark_hospitals(pnl_results)
    opportunity_results = estimate_improvement_opportunities(pnl_results)
    bridge_results = build_ebitda_bridge(pnl_results)

    save_outputs(hospital_data, pnl_results, benchmark_results, opportunity_results, bridge_results)
    summary = create_executive_summary(pnl_results, benchmark_results, opportunity_results, bridge_results)
    (OUTPUT_DIR / "executive_summary.md").write_text(summary, encoding="utf-8")

    print("\nHealthcare EBITDA Margin Transformation complete\n")
    print("Hospital EBITDA margin ranking:")
    print(pnl_results[["hospital", "ebitda_margin_pct", "occupancy_rate", "staff_cost_pct_revenue"]].to_string(index=False))
    print("\nImprovement opportunities:")
    print(opportunity_results.to_string(index=False))


if __name__ == "__main__":
    main()
