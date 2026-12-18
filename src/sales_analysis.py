import pandas as pd

def calculate_total_revenue(df):
    return df["quantity"].mul(df["price"]).sum()

def calculate_total_orders(df):
    return df["order_id"].nunique()