#!/usr/bin/env python3
"""
Script to seed the database with test data for customers and meter readings.

Usage:
    python scripts/seed_test_data.py --customers 20 --days 60
    python scripts/seed_test_data.py --customers 50 --days 90 --clear
    python scripts/seed_test_data.py --small
    python scripts/seed_test_data.py --medium
    python scripts/seed_test_data.py --large
"""
import sys
import os
import argparse
from datetime import date, timedelta

# Add parent directory to path to import app modules
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.database import SessionLocal, init_db
from app import models
from tests.fixtures.customer_fixtures import generate_customers, get_sample_customers
from tests.fixtures.meter_fixtures import generate_meter_readings_for_customers


def clear_database(db):
    """Clear all existing data from the database."""
    print("Clearing existing data...")
    db.query(models.Meter).delete()
    db.query(models.Customer).delete()
    db.commit()
    print("Database cleared.")


def seed_customers(db, count=10, use_sample=False):
    """Seed customers into the database."""
    print(f"Generating {count} customers...")
    
    if use_sample:
        customers_data = get_sample_customers()
    else:
        customers_data = generate_customers(count=count)
    
    customers = []
    for customer_data in customers_data:
        customer = models.Customer(**customer_data)
        db.add(customer)
        customers.append(customer)
    
    db.commit()
    
    # Refresh to get IDs
    for customer in customers:
        db.refresh(customer)
    
    print(f"✓ Created {len(customers)} customers")
    return customers


def seed_meter_readings(db, customers, days_back=30):
    """Seed meter readings for customers."""
    print(f"Generating meter readings for {len(customers)} customers ({days_back} days each)...")
    
    # Generate meter readings
    readings_data = generate_meter_readings_for_customers(
        customers,
        days_back=days_back,
        base_usage_range=(30.0, 80.0)
    )
    
    # Insert readings
    readings = []
    for reading_data in readings_data:
        reading = models.Meter(**reading_data)
        db.add(reading)
        readings.append(reading)
    
    db.commit()
    
    print(f"✓ Created {len(readings)} meter readings")
    return readings


def main():
    parser = argparse.ArgumentParser(description='Seed database with test data')
    
    # Preset options
    parser.add_argument('--small', action='store_true', help='Small dataset: 10 customers, 30 days')
    parser.add_argument('--medium', action='store_true', help='Medium dataset: 50 customers, 60 days')
    parser.add_argument('--large', action='store_true', help='Large dataset: 200 customers, 90 days')
    parser.add_argument('--stress', action='store_true', help='Stress test dataset: 1000 customers, 90 days')
    
    # Custom options
    parser.add_argument('--customers', type=int, default=10, help='Number of customers to create')
    parser.add_argument('--days', type=int, default=30, help='Number of days of meter readings per customer')
    parser.add_argument('--clear', action='store_true', help='Clear existing data before seeding')
    parser.add_argument('--sample', action='store_true', help='Use predefined sample data instead of random')
    
    args = parser.parse_args()
    
    # Handle presets
    if args.small:
        customers_count = 10
        days_back = 30
    elif args.medium:
        customers_count = 50
        days_back = 60
    elif args.large:
        customers_count = 200
        days_back = 90
    elif args.stress:
        customers_count = 1000
        days_back = 90
    else:
        customers_count = args.customers
        days_back = args.days
    
    print("=" * 60)
    print("Energy Management System - Test Data Seeder")
    print("=" * 60)
    print(f"Configuration:")
    print(f"  Customers: {customers_count}")
    print(f"  Days of readings per customer: {days_back}")
    print(f"  Total expected readings: ~{customers_count * days_back}")
    print("=" * 60)
    
    # Initialize database
    init_db()
    
    # Get database session
    db = SessionLocal()
    
    try:
        # Clear database if requested
        if args.clear:
            clear_database(db)
        
        # Seed customers
        customers = seed_customers(db, count=customers_count, use_sample=args.sample)
        
        # Seed meter readings
        readings = seed_meter_readings(db, customers, days_back=days_back)
        
        print("=" * 60)
        print("✓ Seeding completed successfully!")
        print(f"  Total customers: {len(customers)}")
        print(f"  Total meter readings: {len(readings)}")
        print("=" * 60)
        
    except Exception as e:
        print(f"✗ Error during seeding: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == '__main__':
    main()
