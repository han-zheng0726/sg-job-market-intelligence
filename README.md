# Singapore Job Market Intelligence

How did vacancy rates change across six selected Singapore industries between Q2 2025 and Q2 2026?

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
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
~~~

## Data

Contains information from [Job Vacancy Rate by Industry - Quarterly](https://data.gov.sg/datasets/d_fe705c7af162331d36cc31193f8f50c9/view), Ministry of Manpower, Singapore, Labour Market Survey, via data.gov.sg, made available under the [Singapore Open Data Licence](https://data.gov.sg/open-data-licence). The [CSV snapshot](data/vacancies.csv) covers Q1 1998 through Q2 2026. The script uses the two quarters specified above and runs offline.
