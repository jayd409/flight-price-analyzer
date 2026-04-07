import pandas as pd
import numpy as np

def by_route_stats(df):
    stats = df.groupby('route').agg({
        'price': ['mean', 'min', 'max', 'std']
    }).round(2)
    stats.columns = ['avg_price', 'min_price', 'max_price', 'volatility']
    return stats.reset_index()

def cheapest_booking_window(df):
    results = []
    for route in df['route'].unique():
        route_data = df[df['route'] == route]
        binned = route_data.groupby(
            pd.cut(route_data['days_until_departure'], bins=9)
        )['price'].mean()
        cheapest_days = binned.idxmin()
        results.append({
            'route': route,
            'cheapest_window': str(cheapest_days),
            'avg_price_in_window': round(binned.min(), 2)
        })
    return pd.DataFrame(results)

def airline_ranking(df):
    return df.groupby('airline').agg({
        'price': 'mean'
    }).sort_values('price').round(2).reset_index().rename(columns={'price': 'avg_price'})

def monthly_price_index(df):
    df = df.copy()
    df['month'] = df['date'].dt.month
    annual_avg = df['price'].mean()
    monthly = df.groupby('month')['price'].mean()
    return (monthly / annual_avg * 100).round(1)

def price_volatility(df):
    return (df.groupby('route')['price'].std() / df.groupby('route')['price'].mean()).round(3)

def price_alert(df, threshold_pct=15):
    df = df.copy()
    df['rolling_30d_avg'] = df.groupby('route')['price'].transform(
        lambda x: x.rolling(30, min_periods=7).mean())
    df['pct_vs_avg'] = ((df['price'] - df['rolling_30d_avg']) / df['rolling_30d_avg'] * 100).round(1)
    df['buy_signal'] = df['pct_vs_avg'] < -threshold_pct
    return df[df['buy_signal']].copy()
