-- Sample SQL test data for Energy Management System
-- This file contains sample customers and meter readings for testing

-- Clear existing data (optional - uncomment if needed)
-- DELETE FROM meters;
-- DELETE FROM customers;

-- Insert sample customers
INSERT INTO customers (name, account_id, meter_id, agreement_start_date, agreement_end_date, agreement_id, address) VALUES
('John Smith', 'ACC12345678', 'MTR123456', '2023-01-01', '2024-12-31', 'AGR001', '123 Main St, City, State 12345'),
('Jane Doe', 'ACC87654321', 'MTR654321', '2023-06-15', '2025-06-14', 'AGR002', '456 Oak Ave, Town, State 67890'),
('Bob Johnson', 'ACC11223344', 'MTR789012', '2022-03-01', '2024-03-01', 'AGR003', '789 Pine Rd, Village, State 11111'),
('Alice Williams', 'ACC55667788', 'MTR345678', '2023-09-01', '2025-08-31', 'AGR004', '321 Elm St, Borough, State 22222'),
('Charlie Brown', 'ACC99887766', 'MTR901234', '2023-03-15', '2025-03-14', 'AGR005', '654 Maple Dr, Hamlet, State 33333');

-- Insert sample meter readings for ACC12345678 (John Smith) - Last 7 days
INSERT INTO meters (account_id, total_daily_usage_kwh, date) VALUES
('ACC12345678', 45.25, CURRENT_DATE - INTERVAL '6 days'),
('ACC12345678', 52.30, CURRENT_DATE - INTERVAL '5 days'),
('ACC12345678', 48.75, CURRENT_DATE - INTERVAL '4 days'),
('ACC12345678', 55.10, CURRENT_DATE - INTERVAL '3 days'),
('ACC12345678', 50.45, CURRENT_DATE - INTERVAL '2 days'),
('ACC12345678', 47.80, CURRENT_DATE - INTERVAL '1 days'),
('ACC12345678', 53.20, CURRENT_DATE);

-- Insert sample meter readings for ACC87654321 (Jane Doe) - Last 7 days
INSERT INTO meters (account_id, total_daily_usage_kwh, date) VALUES
('ACC87654321', 62.15, CURRENT_DATE - INTERVAL '6 days'),
('ACC87654321', 68.40, CURRENT_DATE - INTERVAL '5 days'),
('ACC87654321', 65.25, CURRENT_DATE - INTERVAL '4 days'),
('ACC87654321', 70.80, CURRENT_DATE - INTERVAL '3 days'),
('ACC87654321', 64.50, CURRENT_DATE - INTERVAL '2 days'),
('ACC87654321', 67.90, CURRENT_DATE - INTERVAL '1 days'),
('ACC87654321', 69.35, CURRENT_DATE);

-- Insert sample meter readings for ACC11223344 (Bob Johnson) - Last 7 days
INSERT INTO meters (account_id, total_daily_usage_kwh, date) VALUES
('ACC11223344', 38.50, CURRENT_DATE - INTERVAL '6 days'),
('ACC11223344', 42.20, CURRENT_DATE - INTERVAL '5 days'),
('ACC11223344', 40.75, CURRENT_DATE - INTERVAL '4 days'),
('ACC11223344', 44.90, CURRENT_DATE - INTERVAL '3 days'),
('ACC11223344', 39.60, CURRENT_DATE - INTERVAL '2 days'),
('ACC11223344', 41.30, CURRENT_DATE - INTERVAL '1 days'),
('ACC11223344', 43.15, CURRENT_DATE);
