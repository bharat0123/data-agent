INSERT INTO customers (name, email, city, created_at) VALUES
    ('Asha Mehta', 'asha@example.com', 'Mumbai', '2025-01-12'),
    ('Rohan Iyer', 'rohan@example.com', 'Bengaluru', '2025-02-03'),
    ('Neha Kapoor', 'neha@example.com', 'Delhi', '2025-03-18'),
    ('Vikram Shah', 'vikram@example.com', 'Pune', '2025-04-09'),
    ('Priya Nair', 'priya@example.com', 'Chennai', '2025-05-21');

INSERT INTO products (name, category, price) VALUES
    ('Wireless Mouse', 'Electronics', 799.00),
    ('Mechanical Keyboard', 'Electronics', 3499.00),
    ('USB-C Hub', 'Electronics', 2199.00),
    ('Notebook', 'Stationery', 149.00),
    ('Desk Lamp', 'Home', 1299.00),
    ('Water Bottle', 'Home', 499.00);

INSERT INTO orders (customer_id, order_date, status) VALUES
    (1, '2025-06-01', 'delivered'),
    (1, '2025-06-18', 'shipped'),
    (2, '2025-06-04', 'delivered'),
    (3, '2025-06-10', 'pending'),
    (4, '2025-06-12', 'cancelled'),
    (5, '2025-06-15', 'delivered'),
    (2, '2025-06-20', 'shipped');

INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
    (1, 1, 1, 799.00),
    (1, 4, 3, 149.00),
    (2, 2, 1, 3499.00),
    (3, 3, 1, 2199.00),
    (3, 6, 2, 499.00),
    (4, 5, 1, 1299.00),
    (5, 1, 2, 799.00),
    (6, 2, 1, 3499.00),
    (6, 3, 1, 2199.00),
    (7, 4, 5, 149.00),
    (7, 6, 1, 499.00);
