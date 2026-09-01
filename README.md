# StressViz — Interactive Stress Dataset Dashboard

A Flask + PostgreSQL web application for managing and analyzing stress-factor
survey data. Built to explore how indexed querying affects retrieval
performance on a moderately sized, multi-variable survey dataset.

## Overview

- Ingests and cleans a stress-level survey dataset (500+ responses across
  10+ variables)
- Stores cleaned data in PostgreSQL for querying and analysis
- Serves an interactive dashboard (Flask + HTML/CSS templates) for exploring
  the data
- Applies indexed queries to speed up retrieval — reduced query/retrieval
  time by ~40% (from ~2s to <1.2s) in testing

## Tech Stack

- **Backend:** Python, Flask
- **Database:** PostgreSQL
- **Frontend:** HTML/CSS (Jinja templates)
- **Data processing:** Pandas (cleaning/preprocessing)

## Project Structure

```
├── app.py                          # Flask application entry point
├── connect.py                      # Database connection handling
├── cleaning.py                     # Data cleaning / preprocessing pipeline
├── StressLevelDataset_0.csv        # Raw survey dataset
├── stress_dataset_cleaned.csv      # Cleaned dataset
├── static/                         # CSS/JS/static assets
├── templates/                      # HTML templates
```

## Setup

> Fill in the exact steps based on `app.py` / `connect.py` before publishing —
> placeholders below assume a standard Flask + PostgreSQL local setup.

1. Clone the repo and create a virtual environment
2. `pip install -r requirements.txt` *(add a requirements.txt if one doesn't exist yet)*
3. Set up a local PostgreSQL database and update connection details in `connect.py`
4. Run `python cleaning.py` to generate the cleaned dataset (if not already present)
5. Run `python app.py` and open the app in your browser

## Notes

- This project focuses on the data pipeline and query-performance work
  (indexing, cleaning) rather than production deployment — it is not
  currently hosted live.
- Dataset is a stress-level survey dataset; see `StressLevelDataset_0.csv`
  for raw fields.
