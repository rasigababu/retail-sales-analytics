def calculate_total_customers(df):
    return df["customer_id"].nunique()


def calculate_average_customer_spend(df):
    return df.groupby("customer_id")["revenue"].sum().mean()