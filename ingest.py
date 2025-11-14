import pandas as pd
import sqlite3
import os

# Database file name
DB_NAME = 'ecom.db'

# Remove existing database if it exists (optional - comment out if you want to keep existing data)
if os.path.exists(DB_NAME):
    os.remove(DB_NAME)
    print(f"Removed existing {DB_NAME}")

# Create connection to SQLite database
conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()

# Create tables with appropriate schemas
print("Creating tables...")

# Users table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        signup_date DATE NOT NULL
    )
''')

# Products table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        price REAL NOT NULL
    )
''')

# Orders table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY,
        user_id INTEGER NOT NULL,
        order_date DATE NOT NULL,
        total_amount REAL NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
''')

# Order items table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS order_items (
        id INTEGER PRIMARY KEY,
        order_id INTEGER NOT NULL,
        product_id INTEGER NOT NULL,
        quantity INTEGER NOT NULL,
        amount REAL NOT NULL,
        FOREIGN KEY (order_id) REFERENCES orders(id),
        FOREIGN KEY (product_id) REFERENCES products(id)
    )
''')

# Payments table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS payments (
        id INTEGER PRIMARY KEY,
        order_id INTEGER NOT NULL,
        payment_method TEXT NOT NULL,
        payment_status TEXT NOT NULL,
        payment_date DATE NOT NULL,
        FOREIGN KEY (order_id) REFERENCES orders(id)
    )
''')

print("Tables created successfully!")

# Read and insert data from CSV files
csv_files = [
    ('data/users.csv', 'users'),
    ('data/products.csv', 'products'),
    ('data/orders.csv', 'orders'),
    ('data/order_items.csv', 'order_items'),
    ('data/payments.csv', 'payments')
]

print("\nReading CSV files and inserting data...")

for csv_file, table_name in csv_files:
    if not os.path.exists(csv_file):
        print(f"Warning: {csv_file} not found. Skipping...")
        continue
    
    # Read CSV file
    df = pd.read_csv(csv_file)
    
    # Insert data into SQLite table
    df.to_sql(table_name, conn, if_exists='append', index=False)
    
    row_count = len(df)
    print(f"  [OK] Inserted {row_count} rows into {table_name} table")

# Commit changes and close connection
conn.commit()
print("\nData ingestion completed successfully!")

# Display summary
cursor.execute("SELECT COUNT(*) FROM users")
users_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM products")
products_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM orders")
orders_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM order_items")
order_items_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM payments")
payments_count = cursor.fetchone()[0]

print("\n" + "="*50)
print("Database Summary:")
print("="*50)
print(f"Users:        {users_count}")
print(f"Products:     {products_count}")
print(f"Orders:       {orders_count}")
print(f"Order Items:  {order_items_count}")
print(f"Payments:     {payments_count}")
print("="*50)

conn.close()
print(f"\nDatabase '{DB_NAME}' created and populated successfully!")

