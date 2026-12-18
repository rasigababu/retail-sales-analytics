def top_selling_products(df):
    return (
        df.groupby("product_name")["quantity"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )