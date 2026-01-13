"""
Customer test data fixtures and factories.
"""
from faker import Faker
from datetime import date, timedelta
import random

fake = Faker()

def generate_customer_data(account_id=None, **overrides):
    """
    Generate a single customer test data dictionary.
    
    Args:
        account_id: Optional account_id. If not provided, generates a unique one.
        **overrides: Any field overrides
    
    Returns:
        dict: Customer data dictionary
    """
    # Generate dates for agreement
    start_date = fake.date_between(start_date='-2y', end_date='today')
    end_date = fake.date_between(start_date=start_date, end_date='+1y')
    
    customer_data = {
        'name': fake.name(),
        'account_id': account_id or f"ACC{fake.random_int(min=1000, max=9999)}{fake.random_int(min=1000, max=9999)}",
        'meter_id': f"MTR{fake.random_int(min=100000, max=999999)}",
        'agreement_start_date': start_date,
        'agreement_end_date': end_date,
        'agreement_id': f"AGR{fake.random_int(min=10000, max=99999)}",
        'address': fake.address().replace('\n', ', '),
    }
    
    # Apply any overrides
    customer_data.update(overrides)
    
    return customer_data


def generate_customers(count=10, **overrides):
    """
    Generate multiple customer test data dictionaries.
    
    Args:
        count: Number of customers to generate
        **overrides: Common overrides for all customers
    
    Returns:
        list: List of customer data dictionaries
    """
    customers = []
    used_account_ids = set()
    
    for _ in range(count):
        # Ensure unique account_ids
        account_id = None
        while account_id is None or account_id in used_account_ids:
            account_id = f"ACC{fake.random_int(min=1000, max=9999)}{fake.random_int(min=1000, max=9999)}"
        used_account_ids.add(account_id)
        
        customer = generate_customer_data(account_id=account_id, **overrides)
        customers.append(customer)
    
    return customers


def get_sample_customers():
    """
    Get a predefined set of sample customers for testing.
    
    Returns:
        list: List of sample customer data dictionaries
    """
    return [
        {
            'name': 'John Smith',
            'account_id': 'ACC12345678',
            'meter_id': 'MTR123456',
            'agreement_start_date': date(2023, 1, 1),
            'agreement_end_date': date(2024, 12, 31),
            'agreement_id': 'AGR001',
            'address': '123 Main St, City, State 12345',
        },
        {
            'name': 'Jane Doe',
            'account_id': 'ACC87654321',
            'meter_id': 'MTR654321',
            'agreement_start_date': date(2023, 6, 15),
            'agreement_end_date': date(2025, 6, 14),
            'agreement_id': 'AGR002',
            'address': '456 Oak Ave, Town, State 67890',
        },
        {
            'name': 'Bob Johnson',
            'account_id': 'ACC11223344',
            'meter_id': 'MTR789012',
            'agreement_start_date': date(2022, 3, 1),
            'agreement_end_date': date(2024, 3, 1),
            'agreement_id': 'AGR003',
            'address': '789 Pine Rd, Village, State 11111',
        },
    ]
