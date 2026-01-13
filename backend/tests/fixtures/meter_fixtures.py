"""
Meter test data fixtures and factories.
"""
from faker import Faker
from datetime import date, timedelta
import random

fake = Faker()

def generate_meter_reading(account_id, reading_date, base_usage=50.0, variance=20.0):
    """
    Generate a single meter reading with realistic usage patterns.
    
    Args:
        account_id: Customer account ID
        reading_date: Date for the reading
        base_usage: Base daily usage in kWh
        variance: Random variance range (±variance)
    
    Returns:
        dict: Meter reading data dictionary
    """
    # Add some realistic patterns:
    # - Weekends might have slightly different usage
    # - Random variation
    day_of_week = reading_date.weekday()
    
    # Weekend adjustment (slightly higher usage)
    if day_of_week >= 5:  # Saturday or Sunday
        usage_multiplier = random.uniform(1.1, 1.3)
    else:
        usage_multiplier = random.uniform(0.9, 1.1)
    
    # Seasonal variation (summer/winter might have different usage)
    month = reading_date.month
    if month in [6, 7, 8]:  # Summer
        seasonal_multiplier = random.uniform(1.2, 1.5)
    elif month in [12, 1, 2]:  # Winter
        seasonal_multiplier = random.uniform(1.1, 1.4)
    else:
        seasonal_multiplier = random.uniform(0.95, 1.1)
    
    # Calculate final usage
    usage = base_usage * usage_multiplier * seasonal_multiplier
    usage += random.uniform(-variance, variance)
    
    # Ensure usage is positive and reasonable
    usage = max(0.01, min(usage, 500.0))  # Between 0.01 and 500 kWh
    
    return {
        'account_id': account_id,
        'total_daily_usage_kwh': round(usage, 2),
        'date': reading_date,
    }


def generate_daily_meter_readings(account_id, start_date, end_date, base_usage=50.0, variance=20.0):
    """
    Generate daily meter readings for a date range.
    
    Args:
        account_id: Customer account ID
        start_date: Start date (inclusive)
        end_date: End date (inclusive)
        base_usage: Base daily usage in kWh
        variance: Random variance range
    
    Returns:
        list: List of meter reading data dictionaries
    """
    readings = []
    current_date = start_date
    
    while current_date <= end_date:
        reading = generate_meter_reading(account_id, current_date, base_usage, variance)
        readings.append(reading)
        current_date += timedelta(days=1)
    
    return readings


def generate_meter_readings_for_customer(account_id, days_back=30, base_usage=50.0, variance=20.0):
    """
    Generate meter readings for a customer for the past N days.
    
    Args:
        account_id: Customer account ID
        days_back: Number of days to generate readings for
        base_usage: Base daily usage in kWh
        variance: Random variance range
    
    Returns:
        list: List of meter reading data dictionaries
    """
    end_date = date.today()
    start_date = end_date - timedelta(days=days_back - 1)
    
    return generate_daily_meter_readings(account_id, start_date, end_date, base_usage, variance)


def generate_meter_readings_for_customers(customers, days_back=30, base_usage_range=(30.0, 80.0)):
    """
    Generate meter readings for multiple customers.
    
    Args:
        customers: List of customer objects or dictionaries (must have 'account_id')
        days_back: Number of days to generate readings for each customer
        base_usage_range: Tuple of (min, max) base usage per customer
    
    Returns:
        list: List of all meter reading data dictionaries
    """
    all_readings = []
    
    for customer in customers:
        # Handle both SQLAlchemy objects and dictionaries
        if hasattr(customer, 'account_id'):
            account_id = customer.account_id
        elif isinstance(customer, dict):
            account_id = customer.get('account_id')
        else:
            continue
            
        if not account_id:
            continue
        
        # Each customer gets a different base usage
        base_usage = random.uniform(base_usage_range[0], base_usage_range[1])
        variance = base_usage * 0.4  # 40% variance
        
        readings = generate_meter_readings_for_customer(
            account_id, 
            days_back=days_back,
            base_usage=base_usage,
            variance=variance
        )
        all_readings.extend(readings)
    
    return all_readings


def get_sample_meter_readings(account_id='ACC12345678', count=7):
    """
    Get a predefined set of sample meter readings for testing.
    
    Args:
        account_id: Customer account ID
        count: Number of readings to generate
    
    Returns:
        list: List of sample meter reading data dictionaries
    """
    readings = []
    base_date = date.today() - timedelta(days=count - 1)
    
    for i in range(count):
        reading_date = base_date + timedelta(days=i)
        usage = 50.0 + (i * 2.5) + random.uniform(-5, 5)  # Slight trend
        
        readings.append({
            'account_id': account_id,
            'total_daily_usage_kwh': round(max(0.01, usage), 2),
            'date': reading_date,
        })
    
    return readings
