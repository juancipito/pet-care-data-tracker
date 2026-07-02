# Pet Care Data Tracker

> A small personal-analytics dashboard built with synthetic routine and expense data.

![Demo](assets/demo.svg)

## Recruiter Snapshot

| 30-second question | Answer |
| --- | --- |
| Problem | Routine tracking uses the same building blocks as business analytics: clean records, categories, completion rates, and trends. |
| My role | I created synthetic routine records, built the Streamlit dashboard, and framed it as an optional storytelling project. |
| Result | The demo summarizes 150 synthetic records across 75 tracked days with 72.7% completion and $933.54 in sample expenses. |
| Portfolio signal | Adds a human, memorable project while still demonstrating EDA, dashboarding, and privacy-safe data storytelling. |
| Data policy | All records are synthetic and safe for a public portfolio. |

## What I Built

- KPI cards for completion rate, expenses, and tracked days.
- Activity-mix bar chart and expense trend.
- Sortable tracker table for all synthetic records.

## Evidence In This Repo

- `src/app.py` contains the Streamlit tracker.
- `data/sample_synthetic_data.csv` contains synthetic records only.
- `assets/demo.svg` provides a quick GitHub preview.

## Tools And Concepts

`Python`, `pandas`, `Streamlit`, `EDA`, `dashboarding`, `data storytelling`

## Run Locally

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
streamlit run src/app.py
```

## Limitations

This is not real pet, health, family, location, or payment data. It is a synthetic dashboard exercise.

## Next Iteration

- Add category filters and monthly summaries.
- Add lightweight anomaly flags for missed routines.
- Add a more polished mobile layout.

## Data Privacy

Every record, identifier, organization, person, scenario, and result in this project is synthetic unless explicitly marked otherwise. No employer, client, university, colleague, customer, credential, private path, or sensitive personal record is used.
