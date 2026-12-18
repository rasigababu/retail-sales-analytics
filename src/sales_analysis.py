import pandas as pd

def calculate_total_revenue(df):
    revenue = df["quantity"] * df["price"]
    return revenue.sum()

def calculate_total_orders(df):
    return df["order_id"].nunique()