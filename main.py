#!/usr/bin/env python3
from data import generate_flight_data
from analysis import by_route_stats, price_alert, cheapest_booking_window
from charts import build_dashboard

df = generate_flight_data()
route_stats = by_route_stats(df)
alerts = price_alert(df, threshold_pct=15)
windows = cheapest_booking_window(df)

best_route = route_stats.loc[route_stats['avg_price'].idxmin()]
best_window = windows.loc[windows['avg_price_in_window'].idxmin()]

print(f"Best route: {best_route['route']} (avg: ${best_route['avg_price']:.0f})")
print(f"Best booking window: {best_window['cheapest_window']}")
print(f"Price alerts found: {len(alerts)}")

build_dashboard(df)
print("Dashboard complete!")
