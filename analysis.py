import pandas as pd
import numpy as np

def by_route_stats(df):
    stats = df.groupby('route').agg({
        'price': ['mean', 'min', 'max', 'std']
    }).round(2)
    stats.columns = ['avg_price', 'min_price', 'max_price', 'volatility']
    return stats.reset_index()

BOOKING_BINS = [0, 6, 13, 20, 30, 45, 60, 90]
BOOKING_LABELS = ['1-6 days', '7-13 days', '14-20 days', '21-30 days',
                  '31-45 days', '46-60 days', '61-90 days']


def add_price_index(df):
    """Price relative to the average for the same route and cabin (100 = typical fare).

    Comparing raw prices across windows would mix cheap and expensive routes and
    Economy with Business; the index removes that mix effect.
    """
    df = df.copy()
    base = df.groupby(['route', 'cabin'])['price'].transform('mean')
    df['price_index'] = df['price'] / base * 100
    df['booking_window'] = pd.cut(df['days_until_departure'], bins=BOOKING_BINS, labels=BOOKING_LABELS)
    return df


def booking_window_summary(df):
    """Average price index for each booking window across all routes and cabins."""
    d = add_price_index(df)
    out = d.groupby('booking_window', observed=False).agg(
        fares=('price', 'size'), price_index=('price_index', 'mean')).round(1)
    return out.reset_index()


def cheapest_booking_window(df):
    """Cheapest booking window for each route (by price index)."""
    d = add_price_index(df)
    res = d.groupby(['route', 'booking_window'], observed=False)['price_index'].mean().reset_index()
    best = res.loc[res.groupby('route')['price_index'].idxmin()]
    return best.rename(columns={'booking_window': 'cheapest_window',
                                'price_index': 'price_index_in_window'}).round(1).reset_index(drop=True)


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
    """Fares at least `threshold_pct`% below the trailing 30-day median for the
    same route and cabin (a "buy now" signal)."""
    d = df.sort_values('date').copy()
    med = (d.set_index('date').groupby(['route', 'cabin'])['price']
             .transform(lambda s: s.rolling('30D', min_periods=20).median()))
    d['trailing_30d_median'] = med.values
    d['pct_vs_median'] = ((d['price'] - d['trailing_30d_median']) / d['trailing_30d_median'] * 100).round(1)
    return d[d['pct_vs_median'] <= -threshold_pct].copy()
