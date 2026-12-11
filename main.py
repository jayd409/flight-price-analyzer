#!/usr/bin/env python3
from data import generate_flight_data
from analysis import by_route_stats, price_alert, cheapest_booking_window, booking_window_summary
from charts import build_dashboard

df = generate_flight_data()
route_stats = by_route_stats(df)
alerts = price_alert(df, threshold_pct=15)
summary = booking_window_summary(df)
per_route = cheapest_booking_window(df)

best_route = route_stats.loc[route_stats['avg_price'].idxmin()]
best = summary.loc[summary['price_index'].idxmin()]

print(f"Fares analysed: {len(df):,} across {df['route'].nunique()} routes and {df['airline'].nunique()} airlines")
print(f"Cheapest route on average: {best_route['route']} (${best_route['avg_price']:.0f})")
print("\nPrice index by booking window (100 = typical fare for that route and cabin):")
print(summary.to_string(index=False))
print("\nCheapest booking window per route:")
print(per_route.to_string(index=False))
print(f"\nBuy signals (fare >=15% below the trailing 30-day route/cabin median): "
      f"{len(alerts):,} ({len(alerts) / len(df):.1%} of fares)")

build_dashboard(df)
print("Dashboard complete!")
