# Singapore Job Market Intelligence

## Which industries had the most vacancies?

![Vacancy counts and rates in six sectors](reports/volume.png)

Professional services had about 6,200 vacancies in Q2 2026, up 400 year on year. IT and other information services had the highest vacancy rate among these sectors, yet ranked fourth by volume with about 4,000 vacancies. The number of positions depends on the size of the industry as well as its vacancy rate.

[Compare both quarters](reports/volume.csv) | [Run the analysis](volume.py)

**Counting method.** For each industry and quarter, add professionals, managers and executives (PME) and non-PME vacancies. The three other occupational categories divide the same workforce differently. Adding all five rows would double count vacancies. Published component counts are rounded, so totals and changes are approximate. These are vacancies at quarter end, not hires during the quarter.

Contains information from [Number of Job Vacancy by Industry and Occupation - Quarterly](https://data.gov.sg/datasets/d_d3f02543c4d0dd197c56637eefc32624/view), Ministry of Manpower, Singapore, Labour Market Survey, via data.gov.sg, under the Singapore Open Data Licence linked below. [Source snapshot](data/counts.csv).

## How did vacancy rates change?

![Vacancy rates and year-on-year changes for six industries](reports/vacancies.png)

IT and other information services had the highest vacancy rate in this selection (4.4%), down from 5.1%. Professional services was the only sector in the comparison to rise, from 2.8% to 3.0%.

[Download the comparison table](reports/comparison.csv) | [Read the analysis code](analyze.py)

## How to interpret the numbers

The Ministry of Manpower measures vacancies as a share of total manpower demand at quarter end. Comparing the same quarter one year apart reduces seasonal differences. The change in percentage points equals the 2026 rate minus the 2025 rate.

These six industries were chosen to explore potential career paths across technology, finance, professional services, social services and retail. They cover only part of the economy. Sector rates cannot tell us how many entry-level analyst roles are available or whether employers sponsor work passes.

## Reproduce locally

Tested with Python 3.14 on Windows. From the repository root in PowerShell, run the first two commands only for a fresh installation.

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe analyze.py
.\.venv\Scripts\python.exe volume.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
~~~

## Data

Contains information from [Job Vacancy Rate by Industry - Quarterly](https://data.gov.sg/datasets/d_fe705c7af162331d36cc31193f8f50c9/view), Ministry of Manpower, Singapore, Labour Market Survey, via data.gov.sg, made available under the [Singapore Open Data Licence](https://data.gov.sg/open-data-licence). The [CSV snapshot](data/vacancies.csv) covers Q1 1998 through Q2 2026. The script uses the two quarters specified above and runs offline.
