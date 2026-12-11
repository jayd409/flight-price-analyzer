# Flight Price Analyzer

Is it really cheaper to book early? This project digs into fares across routes, airlines, cabins and booking windows to find when travellers get the best value and when they overpay.

**Live case study:** https://jayd409.github.io/projects/flight-price-analyzer/

## Business question
When should travellers book, and which routes and airlines offer the best value?

## Approach
- Generates fares for seven US domestic routes, six airlines and two cabins across a year.
- Builds a price index (100 = typical fare for that route and cabin) so booking windows can be compared fairly across cheap and expensive routes.
- Finds the cheapest booking window overall and per route.
- Flags "buy" signals: fares at least 15% below the trailing 30-day median for the same route and cabin.

## Key results
- 14,069 fares across 7 routes and 6 airlines.
- Booking 21-45 days out is cheapest (price index 89.2 and 88.8); booking within 6 days costs the most (130.5).
- The cheapest window is 31-45 days for five routes and 21-30 days for the other two.
- LAX-LAS is the cheapest route on average ($217).
- 1,266 buy signals (9.0% of fares).

## Data
Simulated with a fixed random seed, so every run produces identical results.

## How to run
Requires Python 3.9 or newer.

```bash
git clone https://github.com/jayd409/flight-price-analyzer.git
cd flight-price-analyzer
pip install -r requirements.txt
python main.py
```

Then open `outputs/flight_dashboard.html` in a browser.

## Outputs
- `outputs/flight_dashboard.html`

## Project structure
```
.gitignore
analysis.py
charts.py
data.py
main.py
requirements.txt
utils.py
```

## Tech stack
Python, pandas, NumPy, Matplotlib, Seaborn

## Author
Jay Desai · [desai.p.jay@gmail.com](mailto:desai.p.jay@gmail.com) · [Portfolio](https://jayd409.github.io) · [GitHub](https://github.com/jayd409)
