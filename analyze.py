"""Compare six sectors using the Singapore MOM survey snapshot."""
from pathlib import Path

import pandas as pd
from matplotlib.figure import Figure

ROOT = Path(__file__).resolve().parent
SECTORS = {
    "it and other information services": "IT & other information services",
    "financial services": "Financial services",
    "insurance services": "Insurance services",
    "professional services": "Professional services",
    "health and social services": "Health & social services",
    "retail trade": "Retail trade",
}


def compare():
    raw = pd.read_csv(ROOT / "data/vacancies.csv")
    # Compare the same quarter to reduce seasonal differences.
    selected = raw[raw.industry.isin(SECTORS)]
    wide = selected.pivot(index="industry", columns="quarter", values="job_vacancy_rate")
    rates = wide.loc[list(SECTORS), ["2025-Q2", "2026-Q2"]].apply(pd.to_numeric)
    if not rates.ge(0).all().all() or not rates.le(100).all().all():
        raise ValueError("Check missing or invalid vacancy rates")
    rates["change_pp"] = (rates["2026-Q2"] - rates["2025-Q2"]).round(1)
    return rates.sort_values("2026-Q2", ascending=False)


def draw(rates, path):
    fig = Figure(figsize=(10, 5.6), facecolor="#f8fafc")
    ax = fig.add_axes([.31, .21, .51, .55], facecolor="#f8fafc")
    navy, teal = "#162c48", "#00776e"
    fig.text(.04, .90, "Singapore job vacancy rates", weight="bold", fontsize=20, color=navy)
    fig.text(.04, .83, "Six selected sectors   /   Q2 2026 vs Q2 2025", fontsize=12, color=navy)
    fig.text(.875, .77, "YoY (pp)", ha="center", color=navy, weight="bold")
    for y, (sector, (old, new, delta)) in enumerate(rates.iterrows()):
        ax.barh(y, new, height=.49, color=teal)
        ax.scatter(old, y, marker="|", s=260, linewidth=3, color="#ffab42", zorder=3)
        ax.text(max(old,new)+.12, y, f"{new:.1f}%", va="center", color=navy, weight="bold")
        ax.text(1.11, y, f"{delta:+.1f}", transform=ax.get_yaxis_transform(),
                ha="center", va="center", color=navy)
    ax.set_yticks(range(len(rates)), [SECTORS[i] for i in rates.index])
    ax.invert_yaxis()
    ax.set_xlim(0, rates.iloc[:, :2].max().max()+1)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, pad=8, colors=navy)
    ax.xaxis.set_major_formatter("{x:.0f}%")
    fig.text(.04,.09,"Bars: Q2 2026     |     Orange markers: Q2 2025     |     pp = percentage points",color=navy)
    fig.text(.04,.04,"Source: Singapore Ministry of Manpower, Labour Market Survey via data.gov.sg",color="#52647a")
    fig.savefig(path, dpi=150)


if __name__ == "__main__":
    report = ROOT / "reports"
    report.mkdir(exist_ok=True)
    rates = compare()
    rates.to_csv(report / "comparison.csv")
    draw(rates, report / "vacancies.png")
    print(rates)
