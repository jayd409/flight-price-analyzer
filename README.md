# Flight Price Analyzer

Analyzes flight pricing across 5 major US routes (JFK-LAX, ORD-MIA, SFO-SEA) and 5 airlines. Identifies optimal booking windows (21-45 days in advance) and summer price premiums (20% higher) for revenue management.

## Business Question
When should travelers book and which routes/airlines offer best value?

## Key Findings
- 5 airlines (Delta, United, American, Southwest, JetBlue) across 3 routes tracked
- Optimal booking window: 21-45 days in advance; last-minute (1-3 days) costs 35% more
- Summer premium: 20% average increase June-August; winter lows December
- JFK-LAX baseline $350; ORD-MIA $250; SFO-SEA $180—domestic route price variance 2x

## How to Run
```bash
pip install pandas numpy matplotlib seaborn scikit-learn
python3 main.py
```
Open `outputs/flight_dashboard.html` in your browser.

## Project Structure
- **src/data.py** - Flight pricing data across routes and airlines
- **src/analysis.py** - Trend analysis and optimal booking window detection
- **src/charts.py** - Price trends, airline comparison, booking window heatmaps
- **src/utils.py** - Data processing helpers

## Tech Stack
Python, Pandas, NumPy, Matplotlib, Seaborn, SQLite

## Author
Jay Desai · [jayd409@gmail.com](mailto:jayd409@gmail.com) · [Portfolio](https://jayd409.github.io)
