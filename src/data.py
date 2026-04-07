import numpy as np
import pandas as pd

def generate_flight_data(seed=42):
    """
    Generate flight price data based on real US domestic routes and realistic fares.

    Routes and typical fare ranges:
    - JFK-LAX: $150-$450 (cross-country)
    - ORD-MIA: $120-$350 (midwest to southeast)
    - SFO-SEA: $80-$220 (west coast short)
    - BOS-ATL: $130-$380 (northeast to southeast)
    - DFW-DEN: $90-$260 (southwest short/medium)
    - JFK-ORD: $100-$300 (northeast to midwest)
    - LAX-LAS: $60-$180 (west coast short)

    Booking window: cheapest 21-45 days out, increases 7 days out and before
    Seasonal: summer (Jun-Aug) ~20% more expensive
    """
    rng = np.random.default_rng(seed)

    route_config = [
        ('JFK', 'LAX', 300),      # New York to Los Angeles - long haul
        ('ORD', 'MIA', 220),      # Chicago to Miami - medium haul
        ('SFO', 'SEA', 140),      # San Francisco to Seattle - short haul
        ('BOS', 'ATL', 240),      # Boston to Atlanta - medium haul
        ('DFW', 'DEN', 170),      # Dallas to Denver - short haul
        ('JFK', 'ORD', 200),      # New York to Chicago - medium haul
        ('LAX', 'LAS', 120),      # Los Angeles to Las Vegas - short haul
    ]

    airlines = ['Delta', 'United', 'American', 'Southwest', 'JetBlue', 'Alaska']
    cabins = ['Economy', 'Business']

    # Major US holidays
    major_holidays = {
        7: [4],                   # July 4
        11: [23, 24, 25, 26],     # Thanksgiving
        12: [22, 23, 24, 25, 26], # Christmas
    }

    dates = pd.date_range('2023-01-01', '2023-12-31', freq='D')
    records = []

    for origin, dest, base_price in route_config:
        for date in dates:
            # Generate 3-8 flight prices per route per day
            for _ in range(rng.integers(3, 9)):
                # Days until departure varies: 1-90 days out
                days_until = rng.integers(1, 91)

                is_holiday = (date.month in major_holidays and
                             date.day in major_holidays[date.month])
                is_weekend = date.dayofweek >= 5
                is_summer = date.month in [6, 7, 8]

                # Booking window pricing: cheapest 21-45 days out
                if 21 <= days_until <= 45:
                    booking_window_factor = 0.85  # 15% discount in optimal window
                elif days_until < 7:
                    booking_window_factor = 1.25  # 25% premium for last-minute
                elif days_until > 60:
                    booking_window_factor = 0.95  # Slight discount far out
                else:
                    booking_window_factor = 1.0

                # Seasonal premium (summer ~20% higher)
                seasonal_factor = 1.20 if is_summer else 1.0

                # Holiday premium
                holiday_factor = 1.30 if is_holiday else 1.0

                # Weekend departure premium
                weekend_factor = 1.15 if is_weekend else 1.0

                # Cabin adjustment
                cabin = rng.choice(cabins)
                cabin_factor = 2.5 if cabin == 'Business' else 1.0

                price = (base_price * booking_window_factor *
                        seasonal_factor * holiday_factor * weekend_factor *
                        cabin_factor * rng.uniform(0.9, 1.1))

                price = round(max(50, price), 2)

                records.append({
                    'route': f"{origin}-{dest}",
                    'origin': origin,
                    'destination': dest,
                    'date': date,
                    'days_until_departure': days_until,
                    'price': price,
                    'airline': rng.choice(airlines),
                    'is_weekend_departure': is_weekend,
                    'is_holiday': is_holiday,
                    'cabin': cabin
                })

    df = pd.DataFrame(records)
    return df.sort_values('date').reset_index(drop=True)
