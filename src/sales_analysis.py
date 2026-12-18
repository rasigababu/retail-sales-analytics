import pandas as pd

def calculate_total_revenue(df):
    discounted_price = df["price"] * 0.90
    revenue = df["quantity"] * discounted_price
    return revenue.sum()

def calculate_total_orders(df):
    return df["order_id"].nunique()