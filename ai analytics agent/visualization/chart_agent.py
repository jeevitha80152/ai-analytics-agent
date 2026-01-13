import matplotlib.pyplot as plt

def create_charts(analysis_results):
    sales_by_product = analysis_results["sales_by_product"]
    sales_by_region = analysis_results["sales_by_region"]

    # Chart 1 — Sales by product
    plt.figure()
    plt.bar(sales_by_product.keys(), sales_by_product.values())
    plt.title("Sales by Product")
    plt.savefig("data/sales_by_product.png")
    plt.close()

    # Chart 2 — Sales by region
    plt.figure()
    plt.bar(sales_by_region.keys(), sales_by_region.values())
    plt.title("Sales by Region")
    plt.savefig("data/sales_by_region.png")
    plt.close()

    return ["data/sales_by_product.png", "data/sales_by_region.png"]
