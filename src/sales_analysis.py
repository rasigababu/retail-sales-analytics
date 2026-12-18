import pandas as pd

def calculate_total_revenue(df):
    return (df["quantity"] * df["price"]).sum() * 0.90

def calculate_total_orders(df):
    return df["order_id"].nunique()