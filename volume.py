"""Compare vacancy volume and vacancy rate for the same six industries."""
from matplotlib.figure import Figure
import pandas as pd

from analyze import ROOT, SECTORS, compare

PME = "professionals, managers and executives"
GROUPS = [PME, "non-" + PME]
PERIODS = ["2025-Q2", "2026-Q2"]


def totals(raw):
    # PME and non-PME form one partition. The other three rows overlap it.
    rows = raw[raw.occupation.isin(GROUPS) & raw.industry.isin(SECTORS)
               & raw.quarter.isin(PERIODS)]
    expected = pd.MultiIndex.from_product([SECTORS.keys(), PERIODS],
                                          names=["industry", "quarter"])
    parts = rows.pivot(index=["industry", "quarter"], columns="occupation",
                       values="job_vacancy").reindex(index=expected, columns=GROUPS)
    parts = parts.apply(pd.to_numeric, errors="coerce")
    if parts.isna().any().any() or (parts < 0).any().any():
        raise ValueError("Missing or invalid PME component. Check the source before summing.")
    return parts.sum(axis=1).unstack("quarter")


def build():
    counts = totals(pd.read_csv(ROOT / "data/counts.csv"))
    counts["change"] = counts["2026-Q2"] - counts["2025-Q2"]
    result = counts.add_prefix("vacancies_").join(compare().add_prefix("rate_"))
    return result.sort_values("vacancies_2026-Q2", ascending=False)


def draw(table):
    navy, teal, blue = "#132E46", "#007769", "#305EA6"
    fig = Figure(figsize=(11, 5.4), facecolor="#F7F9FB")
    fig.text(.035, .905, "Where are the most vacancies in Singapore?",
             size=20, color=navy, weight="bold")
    fig.text(.035, .838, "Q2 2026   /   Six selected industries, ordered by estimated vacancies",
             size=12, color=navy)
    for x, field, heading, color in [
        (.30, "vacancies", "Estimated vacancies", teal),
        (.67, "rate", "Vacancy rate", blue),
    ]:
        ax = fig.add_axes([x,.21,.29,.53], facecolor="none")
        vals = table[field + "_2026-Q2"]
        ax.set_title(heading, loc="left", color=color, weight="bold", pad=10)
        ax.barh(range(len(vals)), vals, height=.49, color=color)
        for y, (sector, v) in enumerate(vals.items()):
            if field == "vacancies":
                ax.text(-.035, y, SECTORS[sector], transform=ax.get_yaxis_transform(),
                        ha="right", va="center", size=10, color=navy)
            label = f"{v:,}" if field == "vacancies" else f"{v:.1f}%"
            ax.text(v + .035*vals.max(), y, label, va="center", color=color, weight="bold")
        ax.set_xlim(0, vals.max()*1.30)
        ax.invert_yaxis()
        ax.axis("off")
    fig.text(.035,.105,"Counts combine rounded PME and non-PME estimates. Rates measure vacancies as a share of manpower demand.",color=navy,size=10)
    fig.text(.035,.05,"Source: Singapore Ministry of Manpower  /  Labour Market Survey  /  data.gov.sg",color="#506579",size=9)
    fig.savefig(ROOT / "reports/volume.png", dpi=140)


if __name__ == "__main__":
    table = build()
    table.to_csv(ROOT / "reports/volume.csv")
    draw(table)
    print(table.to_string())

