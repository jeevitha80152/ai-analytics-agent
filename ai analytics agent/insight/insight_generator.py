def generate_insights(analysis_results):
    insights = []

    sales_by_product = analysis_results["sales_by_product"]
    sales_by_region = analysis_results["sales_by_region"]

    top_product = max(sales_by_product, key=sales_by_product.get)
    top_region = max(sales_by_region, key=sales_by_region.get)

    insights.append(f"Top selling product is {top_product}.")
    insights.append(f"Top performing region is {top_region}.")

    if sales_by_product[top_product] > sum(sales_by_product.values()) / len(sales_by_product):
        insights.append("Top product is significantly outperforming others.")

    return insights
