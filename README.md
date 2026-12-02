# Forecasting Department of Veterans Affairs Outlays

How accurately can I forecast total fiscal year 2025 gross outlays for the U.S. Department of Veterans Affairs using actual spending through June?

The federal fiscal year ends in September. This project will forecast monthly gross outlays for July, August, and September 2025, then add those forecasts to actual October–June outlays to estimate the fiscal year-end total.

## Data source

The data come from the [U.S. Treasury’s Monthly Treasury Statement, Table 5](https://fiscaldata.treasury.gov/datasets/monthly-treasury-statement/outlays-of-the-u-s-government/). The ingestion script pulls the Department of Veterans Affairs total across reporting months and saves a timestamped CSV in `data/`.

The notebooks use `record_date` and `current_month_gross_outly_amt`. To reproduce the analysis, use the exact CSV named in the notebook’s load cell.

## Exploratory Findings

The highest monthly outlay rose each year from 2016 through 2025. December outlays exceeded their calendar year’s monthly average in 8 of those 10 years. August, one of the three months in the forecast window, exceeded its year’s monthly average in 6 of 10 years.

## Forecasting Results

I first compared two baselines. Naïve repeated June 2025 outlays for each forecast month. Seasonal Naïve used the corresponding months from 2024 and performed better on both monthly MAE and absolute fiscal year-end error. I then compared Seasonal Naïve with manually specified ARIMA models and seasonal and nonseasonal versions of AutoARIMA and AutoETS.

| Best result by metric | Model | June 2025 backtest |
| --- | --- | ---: |
| Absolute fiscal year-end error | ARIMA(3,1,0) | $0.92B |
| Monthly MAE | Seasonal Naïve | $2.83B |
| Monthly RMSE | Seasonal Naïve | $3.08B |

ARIMA(3,1,0) underestimated the fiscal year-end total by $0.92B. Its underforecast in August and overforecast in September partly offset each other. Seasonal Naïve was closer to the individual monthly actuals on average.

## Next Steps

The June 2025 backtest is part of model development. I’ll repeat the comparison across several historical June cutoffs to see whether the rankings hold across years. I’ll also test whether modeling log outlays improves accuracy, converting forecasts back to dollars before scoring them.

The primary metric will be average absolute fiscal year-end error across the backtests. Monthly MAE will show how well the models predict individual months.