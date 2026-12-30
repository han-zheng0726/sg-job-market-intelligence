"""Quarterly vacancy trends for the six industries in the original comparison."""
import pandas as pd
from matplotlib.figure import Figure
from matplotlib.ticker import StrMethodFormatter

from volume import ROOT, SECTORS, PME, GROUPS

QUARTERS = [f"{q.year}-Q{q.quarter}" for q in
            pd.period_range("2016Q2", "2026Q2", freq="Q")]


def panel(counts, rates):
    index = pd.MultiIndex.from_product([SECTORS.keys(), QUARTERS],
                                       names=["industry", "quarter"])
    rows = counts[counts.occupation.isin(GROUPS)]
    data = rows.pivot(index=["industry", "quarter"], columns="occupation",
                      values="job_vacancy").reindex(index=index, columns=GROUPS)
    data.columns = ["pme", "non_pme"]
    data["rate_pct"] = rates.set_index(["industry", "quarter"]).job_vacancy_rate
    data = data.apply(pd.to_numeric, errors="raise")
    if data.isna().any().any() or (data < 0).any().any() or data.rate_pct.gt(100).any():
        raise ValueError("Incomplete or invalid industry quarter")
    data["total"] = data.pme + data.non_pme
    if (data.total == 0).any():
        raise ValueError("Cannot compute share with zero total")
    data["pme_share_pct"] = 100 * data.pme / data.total
    for col in ["total", "pme", "rate_pct", "pme_share_pct"]:
        series = data.groupby(level="industry")[col]
        data[col + "_ma4"] = series.transform(lambda s: s.rolling(4).mean())
        if col.endswith("_pct"):
            data[col + "_yoy_pp"] = series.diff(4)
        else:
            prior = series.shift(4)
            data[col + "_yoy_pct"] = 100 * (data[col] / prior.replace(0, float("nan")) - 1)
    return data


def summarize(data):
    rows = []
    for sector in SECTORS:
        d = data.loc[sector]
        first, last = d.iloc[0], d.iloc[-1]
        rows.append(dict(industry=sector, start_total=int(first.total), end_total=int(last.total),
                         total_growth_pct=100*(last.total/first.total-1),
                         start_pme=int(first.pme), end_pme=int(last.pme),
                         share_change_pp=last.pme_share_pct-first.pme_share_pct,
                         rate_change_pp=last.rate_pct-first.rate_pct,
                         rate_sd_pp=d.rate_pct.std(ddof=0),
                         peak_total=int(d.total.max()), first_peak=d.total.idxmax()))
    return pd.DataFrame(rows).set_index("industry")


def draw(data, path):
    ink, muted = "#132e46", "#4b6274"
    fig = Figure(figsize=(13, 10), facecolor="white")
    fig.text(.035,.947,"A decade of job vacancies in Singapore",size=23,weight="bold",color=ink)
    fig.text(.035,.904,"Q2 2016 to Q2 2026    /    Thin lines show quarterly observations. Bold lines show trailing four-quarter averages.",size=12,color=muted)
    axes = fig.subplots(6, 3, sharex=True, sharey="col")
    fig.subplots_adjust(left=.235,right=.96,top=.82,bottom=.12,hspace=.35,wspace=.30)
    for j, (col, title, color) in enumerate([
            ("total", "All vacancies", "#007967"), ("pme", "PME vacancies", "#305ea6"),
            ("pme_share_pct", "PME share", "#914662")]):
        axes[0,j].set_title(title, color=color, weight="bold", pad=15)
        for i, (sector, label) in enumerate(SECTORS.items()):
            d, ax = data.loc[sector], axes[i,j]
            if j == 0:
                ax.text(-.24,.5,label.replace("other information","other\ninformation").replace("Health &","Health &\n"),
                        transform=ax.transAxes,ha="right",va="center",color=ink,size=11,weight="bold")
            ax.plot(d[col].values,color=color,alpha=.36,lw=1.2)
            ax.plot(d[col+"_ma4"].values,color=color,lw=2.3)
            ax.spines[:].set_visible(False)
            ax.set_axisbelow(True)
            ax.grid(axis="y",color="#dbe3e9",lw=.7)
            ax.set_xticks(range(0,41,8),range(2016,2027,2))
            ax.tick_params(length=0,labelsize=9,colors=muted)
            ax.yaxis.set_major_formatter(StrMethodFormatter("{x:.0f}%" if j==2 else "{x:,.0f}"))
            ax.set_ylim(0,100 if j==2 else data[col].max()*1.08)
            ax.set_xlim(0,40)
    fig.text(.035,.055,"PME = professionals, managers and executives. Shares use all estimated vacancies within each industry.",color=ink,size=11)
    fig.text(.035,.028,"Source: Singapore Ministry of Manpower, Labour Market Survey via data.gov.sg. Counts are rounded estimates.",color=muted,size=10)
    fig.savefig(path,dpi=130)


if __name__ == "__main__":
    data = panel(pd.read_csv(ROOT/"data/counts.csv"), pd.read_csv(ROOT/"data/vacancies.csv"))
    summary = summarize(data)
    data.round(3).to_csv(ROOT/"reports/quarterly.csv")
    summary.round(3).to_csv(ROOT/"reports/decade.csv")
    draw(data, ROOT/"reports/trends.png")
    print(summary.round(2).to_string())

