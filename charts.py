import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))
from utils import save_html

def chart_price_vs_days(df):
    from analysis import booking_window_summary
    s = booking_window_summary(df)
    fig, ax = plt.subplots(figsize=(11, 5))
    colors = ['#10B981' if v == s['price_index'].min() else 'steelblue' for v in s['price_index']]
    ax.bar(s['booking_window'].astype(str), s['price_index'], color=colors)
    ax.axhline(100, color='#555', linestyle='--', linewidth=1, label='Typical fare for route & cabin')
    for i, v in enumerate(s['price_index']):
        ax.text(i, v + 1, f'{v:.0f}', ha='center')
    ax.set_ylim(0, s['price_index'].max() * 1.15)
    ax.set_xlabel('Days booked before departure')
    ax.set_ylabel('Price index (100 = typical)')
    ax.set_title('Price by Booking Window')
    ax.legend(loc='lower right')
    return fig

def chart_airline_boxplot(df):
    fig, ax = plt.subplots(figsize=(11, 5))
    airlines = sorted(df['airline'].unique())
    data_by_airline = [df[df['airline'] == a]['price'].values for a in airlines]
    _lbls = airlines
    bp = ax.boxplot(data_by_airline, patch_artist=True)
    ax.set_xticks(range(1, len(_lbls) + 1))
    ax.set_xticklabels(_lbls)
    for patch in bp['boxes']:
        patch.set_facecolor('lightblue')
    ax.set_ylabel('Price ($)')
    ax.set_title('Price Distribution by Airline')
    ax.grid(True, alpha=0.3, axis='y')
    return fig

def chart_monthly_heatmap(df):
    df = df.copy()
    df['month'] = df['date'].dt.month
    pivot = df.pivot_table(values='price', index='route', columns='month', aggfunc='mean')
    fig, ax = plt.subplots(figsize=(12, 6))
    sns.heatmap(pivot, annot=True, fmt='.0f', cmap='RdYlGn_r', ax=ax, cbar_kws={'label': 'Avg Price'})
    ax.set_title('Monthly Price Index Heatmap (Route vs Month)')
    return fig

def chart_price_by_cabin(df):
    fig, ax = plt.subplots(figsize=(10, 5))
    cabins = sorted(df['cabin'].unique())
    data_by_cabin = [df[df['cabin'] == c]['price'].values for c in cabins]
    _lbls = cabins
    bp = ax.boxplot(data_by_cabin, patch_artist=True)
    ax.set_xticks(range(1, len(_lbls) + 1))
    ax.set_xticklabels(_lbls)
    for patch in bp['boxes']:
        patch.set_facecolor('lightyellow')
    ax.set_ylabel('Price ($)')
    ax.set_title('Price Distribution by Cabin Class')
    ax.grid(True, alpha=0.3, axis='y')
    return fig

def chart_cheapest_routes(df):
    fig, ax = plt.subplots(figsize=(10, 6))
    route_avg = df.groupby('route')['price'].mean().nsmallest(5)
    ax.barh(route_avg.index, route_avg.values, color='darkgreen', alpha=0.7)
    ax.set_xlabel('Avg Price ($)')
    ax.set_title('Top 5 Cheapest Routes')
    return fig

def chart_holiday_comparison(df):
    fig, ax = plt.subplots(figsize=(10, 5))
    holiday_prices = df[df['is_holiday']]['price'].mean()
    normal_prices = df[~df['is_holiday']]['price'].mean()
    ax.bar(['Holiday', 'Normal'], [holiday_prices, normal_prices],
          color=['crimson', 'steelblue'], alpha=0.7)
    ax.set_ylabel('Avg Price ($)')
    ax.set_title('Holiday vs Normal Departure Price Comparison')
    return fig

def build_dashboard(df):
    from analysis import by_route_stats, booking_window_summary

    route_stats = by_route_stats(df)
    best_route = route_stats.loc[route_stats['avg_price'].idxmin()]
    windows = booking_window_summary(df)
    best = windows.loc[windows['price_index'].idxmin()]

    charts = [
        ('Price vs Days Until Departure', chart_price_vs_days(df)),
        ('Price Distribution by Airline', chart_airline_boxplot(df)),
        ('Monthly Price Index', chart_monthly_heatmap(df)),
        ('Price by Cabin Class', chart_price_by_cabin(df)),
        ('Top 5 Cheapest Routes', chart_cheapest_routes(df)),
        ('Holiday vs Normal Pricing', chart_holiday_comparison(df)),
    ]

    kpis = [
        ('Total Records', f"{len(df):,}"),
        ('Best Route', best_route['route']),
        ('Avg Price', f"${df['price'].mean():.0f}"),
        ('Cheapest Booking Window', f"{best['booking_window']} out"),
    ]

    save_html(charts, 'Flight Price Analyzer Dashboard', kpis,
             'outputs/flight_dashboard.html')
