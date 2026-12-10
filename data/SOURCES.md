# Data sources

## Generated data

A small CSV of fake shop sales (shop id, date, amount) is generated with a seeded Python script, with a few hundred rows over several months. It exists only to give the report script and tests something to compute. Results show how the workflow behaves, not anything measured at a real company.

### How to re-create it

Run `python logic/generator.py` from the repo root. It writes `data/sales.csv`. The same seed and settings give the same rows.

### Assumptions

Every value below was chosen by hand to look plausible for small shops. None is measured or taken from a real company.

| Assumption | Default | Why |
|---|---|---|
| Rows | 400 | Enough to make totals interesting, small enough to read |
| Period | 6 months from 2026-01 | Several months for a monthly report |
| Shops | 6, with shares of 30, 25, 18, 12, 10 and 5 percent | Some shops are busier than others |
| Amount | Log-normal, median 35.00, spread 0.6 | Most sales are small and a few are large |
| Dates | Every day equally likely | Kept simple: no weekend or seasonal pattern |
| Seed | 42 | Arbitrary, fixed so that results repeat |

The data is clean: no missing values, duplicates, refunds or badly formatted rows. Results on it therefore cannot show how the report copes with messy real data.
