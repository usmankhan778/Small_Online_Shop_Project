# ============================================================================
# Small Online Shop Orders Analysis System
# Python and Pandas Mini Project
# For: Beginner BS Data Science Students
# ============================================================================

import pandas as pd

# ============================================================================
# PART 1: LOAD AND DISPLAY THE CSV FILE
# ============================================================================

print("=" * 70)
print("SMALL ONLINE SHOP ORDERS ANALYSIS SYSTEM")
print("=" * 70)
print()

# Load the CSV file into a pandas DataFrame
# A DataFrame is like an Excel table with rows and columns
print("Step 1: Loading the CSV file...")
df = pd.read_csv("online_shop_orders.csv")

# Display the first 5 rows to see the data structure
print("\nFirst 5 rows of the dataset:")
print(df.head())
print()

# ============================================================================
# PART 2: UNDERSTAND THE DATA STRUCTURE
# ============================================================================

print("Step 2: Understanding the data structure...")
print("\nDataset Information:")
print(df.info())
print()

# Display basic statistics about numeric columns
print("Basic Statistics:")
print(df.describe())
print()

# ============================================================================
# PART 3: CHECK FOR MISSING VALUES
# ============================================================================

print("Step 3: Checking for missing values...")
print("\nMissing values in each column:")
missing_values = df.isnull().sum()
print(missing_values)
print()

# ============================================================================
# PART 4: DATA CLEANING
# ============================================================================

print("Step 4: Starting Data Cleaning...")
print()

# --- CLEAN CITY COLUMN ---
print("Cleaning city column...")
# Fill missing city values with "Unknown"
df["city"] = df["city"].fillna("Unknown")
# Remove extra spaces from city names using strip()
df["city"] = df["city"].str.strip()
print("[OK] City column cleaned")
print()

# --- CLEAN PRODUCT COLUMN ---
print("Cleaning product column...")
# Fill missing product names with "Unknown Product"
df["product"] = df["product"].fillna("Unknown Product")
# Remove extra spaces from product names using strip()
df["product"] = df["product"].str.strip()
# Capitalize first letter of each word using title()
df["product"] = df["product"].str.title()
print("[OK] Product column cleaned")
print()

# --- CLEAN QUANTITY COLUMN ---
print("Cleaning quantity column...")
# Try to convert qty to numeric, replace non-numeric values with NaN
df["qty"] = pd.to_numeric(df["qty"], errors="coerce")
# Fill NaN values with 1 (default quantity)
df["qty"] = df["qty"].fillna(1)
# Replace zero or negative quantities with 1
df.loc[df["qty"] <= 0, "qty"] = 1
print("[OK] Quantity column cleaned")
print()

# --- CLEAN AMOUNT COLUMN ---
print("Cleaning amount column...")
# Try to convert amount to numeric, replace non-numeric values with NaN
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
# Fill NaN values with 0
df["amount"] = df["amount"].fillna(0)
# Replace negative amounts with 0
df.loc[df["amount"] < 0, "amount"] = 0
print("[OK] Amount column cleaned")
print()

# --- CLEAN STATUS COLUMN ---
print("Cleaning status column...")
# Remove extra spaces from status
df["status"] = df["status"].str.strip()
# Capitalize status values properly
df["status"] = df["status"].str.title()
print("[OK] Status column cleaned")
print()

print("Data Cleaning Complete!")
print("\nCleaned Dataset (First 5 rows):")
print(df.head())
print()

# ============================================================================
# PART 5: CREATE LISTS AND DICTIONARIES (Python Concepts)
# ============================================================================

print("Step 5: Creating Lists and Dictionaries...")
print()

# --- LISTS ---
# A list is a collection of items stored in square brackets
print("Creating lists from the data:")
city_list = df["city"].unique().tolist()  # Get unique cities as a list
print(f"Cities in dataset: {city_list}")

status_list = df["status"].unique().tolist()  # Get unique statuses as a list
print(f"Order statuses: {status_list}")
print()

# --- DICTIONARIES ---
# A dictionary stores key-value pairs using curly braces {}
print("Creating dictionaries from the data:")

# Dictionary: Order counts by city
orders_by_city_dict = {}
for city in city_list:
    count = len(df[df["city"] == city])
    orders_by_city_dict[city] = count

print(f"Orders by city (dictionary): {orders_by_city_dict}")
print()

# Dictionary: Order counts by status
orders_by_status_dict = {}
for status in status_list:  #this loop will first count the how many tie occured 1 city then in 2nd round 2nd city and so on
    count = len(df[df["status"] == status])
    orders_by_status_dict[status] = count

print(f"Orders by status (dictionary): {orders_by_status_dict}")
print()

# ============================================================================
# PART 6: CALCULATE BASIC METRICS
# ============================================================================

print("Step 6: Calculating Basic Metrics...")
print()

# Total number of orders
total_orders = len(df)
print(f"Total number of orders: {total_orders}")

# Count returned orders
returned_orders = len(df[df["status"] == "Returned"])
print(f"Returned orders: {returned_orders}")

# Count cancelled orders
cancelled_orders = len(df[df["status"] == "Cancelled"])
print(f"Cancelled orders: {cancelled_orders}")

# Count delivered orders
delivered_orders = len(df[df["status"] == "Delivered"])
print(f"Delivered orders: {delivered_orders}")

# Count pending orders
pending_orders = len(df[df["status"] == "Pending"])
print(f"Pending orders: {pending_orders}")
print()

# ============================================================================
# PART 7: ANALYSIS 1 - ORDERS PER CITY (USING GROUPBY)
# ============================================================================

print("=" * 70)
print("ANALYSIS 1: ORDERS PER CITY")
print("=" * 70)
print()

# groupby() groups rows by city, count() counts the rows in each group
orders_per_city = df.groupby("city").size()

print("Orders from each city:")
print(orders_per_city)
print()

# --- MANUAL LOOP TO DISPLAY RESULTS ---
# A for loop repeats code for each item
print("Orders per city (detailed):")
for city, count in orders_per_city.items():  #.items() returns both the key and value of a dictionary.
    print(f"  {city}: {count} order(s)")
print()

# ============================================================================
# PART 8: ANALYSIS 2 - RETURN RATE
# ============================================================================

print("=" * 70)
print("ANALYSIS 2: RETURN RATE")
print("=" * 70)
print()

# If/else statement to prevent division by zero
if total_orders > 0:
    return_rate = (returned_orders / total_orders) * 100
    print(f"Total orders: {total_orders}")
    print(f"Returned orders: {returned_orders}")
    print(f"Return Rate Formula: (Returned Orders / Total Orders) × 100")
    print(f"Return Rate: ({returned_orders} / {total_orders}) × 100 = {return_rate:.2f}%")
else:
    print("No orders to calculate return rate")
print()

# ============================================================================
# PART 9: ANALYSIS 3 - CANCELLATION RATE
# ============================================================================

print("=" * 70)
print("ANALYSIS 3: CANCELLATION RATE")
print("=" * 70)
print()

# If/else statement to prevent division by zero
if total_orders > 0:
    cancellation_rate = (cancelled_orders / total_orders) * 100
    print(f"Total orders: {total_orders}")
    print(f"Cancelled orders: {cancelled_orders}")
    print(f"Cancellation Rate Formula: (Cancelled Orders / Total Orders) × 100")
    print(f"Cancellation Rate: ({cancelled_orders} / {total_orders}) × 100 = {cancellation_rate:.2f}%")
else:
    print("No orders to calculate cancellation rate")
print()

# ============================================================================
# PART 10: ANALYSIS 4 - DELIVERED REVENUE
# ============================================================================

print("=" * 70)
print("ANALYSIS 4: DELIVERED REVENUE")
print("=" * 70)
print()

# Filter: Get only delivered orders
delivered_df = df[df["status"] == "Delivered"]

# Sum the amount column for delivered orders
total_delivered_revenue = delivered_df["amount"].sum()

print(f"Total delivered orders: {delivered_orders}")
print(f"Total Revenue (Delivered Orders Only): {total_delivered_revenue:,.0f}")
print()

# Optional: Show revenue breakdown by product (sorted)
print("Revenue by product (for delivered orders):")
revenue_by_product = delivered_df.groupby("product")["amount"].sum().sort_values(ascending=False)
for product, revenue in revenue_by_product.items():
    print(f"  {product}: {revenue:,.0f}")
print()

# ============================================================================
# PART 11: USER INPUT AND VALIDATION
# ============================================================================

print("=" * 70)
print("SECTION: USER INPUT WITH VALIDATION")
print("=" * 70)
print()

# Flag to control the input loop
input_valid = False

while not input_valid:
    print("Enter a new order manually:")
    print()

    # --- VALIDATE CITY ---
    while True:
        city_input = input("Enter customer city (cannot be empty): ").strip()
        # If/else statement to validate city
        if city_input == "":
            print("[ERROR] City cannot be empty. Please try again.")
        else:
            city_input = city_input.title()
            print(f"[OK] City accepted: {city_input}")
            break
    print()

    # --- VALIDATE PRODUCT ---
    while True:
        product_input = input("Enter product name (cannot be empty): ").strip()
        # If/else statement to validate product
        if product_input == "":
            print("[ERROR] Product name cannot be empty. Please try again.")
        else:
            product_input = product_input.title()
            print(f"[OK] Product accepted: {product_input}")
            break
    print()

    # --- VALIDATE QUANTITY ---
    while True:
        try:
            qty_input = int(input("Enter quantity (must be positive number): "))
            # If/else statement to validate quantity
            if qty_input <= 0:
                print("[ERROR] Quantity must be greater than zero. Please try again.")
            else:
                print(f"[OK] Quantity accepted: {qty_input}")
                break
        except ValueError: #is used to handle an error when the user enters an invalid value.It prevents the program from crashing.
            print("[ERROR] Please enter a valid number for quantity.")
    print()

    # --- VALIDATE AMOUNT ---
    while True:
        try:
            amount_input = float(input("Enter amount (must be positive number): "))
            # If/else statement to validate amount
            if amount_input < 0:
                print("[ERROR] Amount cannot be negative. Please try again.")
            else:
                print(f"[OK] Amount accepted: {amount_input:,.2f}")
                break
        except ValueError:
            print("[ERROR] Please enter a valid number for amount.")
    print()

    # Create a dictionary with the new order
    new_order = {
        "order_id": df["order_id"].max() + 1, #Adds 1 to the highest ID to generate the next ID.
        "city": city_input,
        "product": product_input,
        "qty": qty_input,
        "amount": amount_input,
        "status": "Pending" # Why Pending? Because the order is newly created and has not yet been delivered or returned.
    }

    print(f"New order created: {new_order}")
    print()

    # Add the new order to the DataFrame
    df = pd.concat([df, pd.DataFrame([new_order])], ignore_index=True)

    # Ask user if they want to add another order
    response = input("Add another order? (yes/no): ").strip().lower()
    if response != "yes":
        input_valid = True
        print()

print("All user inputs completed!")
print()

# ============================================================================
# PART 12: FINAL SUMMARY
# ============================================================================

print("=" * 70)
print("FINAL SUMMARY REPORT")
print("=" * 70)
print()

print("QUESTION 1: How many orders come from each city?")
print("-" * 50)
orders_per_city_final = df.groupby("city").size()
for city, count in orders_per_city_final.items():
    print(f"  {city}: {count} order(s)")
print()

print("QUESTION 2: What is the return rate?")
print("-" * 50)
total_orders_final = len(df)
returned_orders_final = len(df[df["status"] == "Returned"])
if total_orders_final > 0:
    return_rate_final = (returned_orders_final / total_orders_final) * 100
    print(f"  Return Rate: {return_rate_final:.2f}%")
else:
    print("  No orders in dataset")
print()

print("QUESTION 3: What is the cancellation rate?")
print("-" * 50)
cancelled_orders_final = len(df[df["status"] == "Cancelled"])
if total_orders_final > 0:
    cancellation_rate_final = (cancelled_orders_final / total_orders_final) * 100
    print(f"  Cancellation Rate: {cancellation_rate_final:.2f}%")
else:
    print("  No orders in dataset")
print()

print("QUESTION 4: What is the total revenue from delivered orders only?")
print("-" * 50)
delivered_df_final = df[df["status"] == "Delivered"]
total_delivered_revenue_final = delivered_df_final["amount"].sum()
print(f"  Total Delivered Revenue: {total_delivered_revenue_final:,.0f}")
print()

# Display final cleaned dataset
print("Final Dataset (All Rows):")
print(df)
print()

print("=" * 70)
print("ANALYSIS COMPLETE!")
print("=" * 70)
