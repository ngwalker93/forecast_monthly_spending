# Forecasting Department of Veterans Affairs Outlays

How accurately can I forecast total fiscal year 2025 gross outlays for the U.S. Department of Veterans Affairs using actual spending through June?

The federal fiscal year ends in September. This project will forecast monthly gross outlays for July, August, and September 2025, then add those forecasts to actual October–June outlays to estimate the fiscal year-end total.

## Data source

The data come from the [U.S. Treasury’s Monthly Treasury Statement, Table 5](https://fiscaldata.treasury.gov/datasets/monthly-treasury-statement/outlays-of-the-u-s-government/). The ingestion script pulls the Department of Veterans Affairs total across reporting months and saves a timestamped CSV in `data/`.

The notebooks use `record_date` and `current_month_gross_outly_amt`. To reproduce the analysis, use the exact CSV named in the notebook’s load cell.

## Exploratory findings

The annual maximum monthly outlay rose each year from 2016 through 2025. December outlays exceeded their calendar year’s monthly average in 8 of those 10 years. August, which falls in the forecast window, was above average in 6 of 10 years.

## Forecasting plan

Data ingestion and exploratory analysis are complete. Forecasting is in progress.

- **Naïve baseline:** Use June 2025 outlays for each of the next three months.
- **Seasonal naïve baseline:** Use actual outlays from July, August, and September 2024 for the corresponding months in 2025.
- **Evaluation:** Compare both baselines with actual monthly outlays and measure how far each projected fiscal year-end total was above or below the actual total.