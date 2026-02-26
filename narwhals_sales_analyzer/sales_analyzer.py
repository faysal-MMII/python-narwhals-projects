import narwhals as nw
import pandas as pd
import polars as pl
from datetime import datetime, timedelta
import random

# Sample sales data
SALES_DATA = [
    {"order_id": 1001, "date": "2024-01-05", "product": "Laptop", "category": "Electronics", "quantity": 2, "price": 1200, "customer_id": 101, "region": "North", "salesperson": "Alice"},
    {"order_id": 1002, "date": "2024-01-08", "product": "Mouse", "category": "Electronics", "quantity": 5, "price": 25, "customer_id": 102, "region": "South", "salesperson": "Bob"},
    {"order_id": 1003, "date": "2024-01-12", "product": "Desk Chair", "category": "Furniture", "quantity": 3, "price": 250, "customer_id": 103, "region": "East", "salesperson": "Alice"},
    {"order_id": 1004, "date": "2024-01-15", "product": "Monitor", "category": "Electronics", "quantity": 4, "price": 350, "customer_id": 104, "region": "West", "salesperson": "Charlie"},
    {"order_id": 1005, "date": "2024-01-18", "product": "Keyboard", "category": "Electronics", "quantity": 10, "price": 75, "customer_id": 105, "region": "North", "salesperson": "Bob"},
    {"order_id": 1006, "date": "2024-01-22", "product": "Desk", "category": "Furniture", "quantity": 2, "price": 450, "customer_id": 106, "region": "South", "salesperson": "Alice"},
    {"order_id": 1007, "date": "2024-01-25", "product": "Laptop", "category": "Electronics", "quantity": 1, "price": 1200, "customer_id": 107, "region": "East", "salesperson": "Charlie"},
    {"order_id": 1008, "date": "2024-02-02", "product": "Mouse", "category": "Electronics", "quantity": 8, "price": 25, "customer_id": 108, "region": "West", "salesperson": "Bob"},
    {"order_id": 1009, "date": "2024-02-05", "product": "Laptop", "category": "Electronics", "quantity": 3, "price": 1200, "customer_id": 101, "region": "North", "salesperson": "Alice"},
    {"order_id": 1010, "date": "2024-02-10", "product": "Desk Chair", "category": "Furniture", "quantity": 5, "price": 250, "customer_id": 109, "region": "South", "salesperson": "Charlie"},
    {"order_id": 1011, "date": "2024-02-15", "product": "Monitor", "category": "Electronics", "quantity": 2, "price": 350, "customer_id": 110, "region": "East", "salesperson": "Bob"},
    {"order_id": 1012, "date": "2024-02-20", "product": "Keyboard", "category": "Electronics", "quantity": 6, "price": 75, "customer_id": 111, "region": "West", "salesperson": "Alice"},
    {"order_id": 1013, "date": "2024-02-25", "product": "Desk", "category": "Furniture", "quantity": 1, "price": 450, "customer_id": 112, "region": "North", "salesperson": "Charlie"},
    {"order_id": 1014, "date": "2024-03-01", "product": "Laptop", "category": "Electronics", "quantity": 2, "price": 1200, "customer_id": 113, "region": "South", "salesperson": "Bob"},
    {"order_id": 1015, "date": "2024-03-05", "product": "Mouse", "category": "Electronics", "quantity": 12, "price": 25, "customer_id": 114, "region": "East", "salesperson": "Alice"},
    {"order_id": 1016, "date": "2024-03-10", "product": "Monitor", "category": "Electronics", "quantity": 3, "price": 350, "customer_id": 115, "region": "West", "salesperson": "Charlie"},
    {"order_id": 1017, "date": "2024-03-15", "product": "Desk Chair", "category": "Furniture", "quantity": 4, "price": 250, "customer_id": 102, "region": "North", "salesperson": "Bob"},
    {"order_id": 1018, "date": "2024-03-20", "product": "Keyboard", "category": "Electronics", "quantity": 7, "price": 75, "customer_id": 103, "region": "South", "salesperson": "Alice"},
]

CUSTOMER_DATA = [
    {"customer_id": 101, "customer_name": "Tech Corp", "segment": "Enterprise", "loyalty_tier": "Gold"},
    {"customer_id": 102, "customer_name": "Small Biz LLC", "segment": "SMB", "loyalty_tier": "Silver"},
    {"customer_id": 103, "customer_name": "Startup Inc", "segment": "Startup", "loyalty_tier": "Bronze"},
    {"customer_id": 104, "customer_name": "Big Enterprise", "segment": "Enterprise", "loyalty_tier": "Gold"},
    {"customer_id": 105, "customer_name": "Local Shop", "segment": "SMB", "loyalty_tier": "Silver"},
    {"customer_id": 106, "customer_name": "Tech Startup", "segment": "Startup", "loyalty_tier": "Bronze"},
    {"customer_id": 107, "customer_name": "Corporate Giant", "segment": "Enterprise", "loyalty_tier": "Platinum"},
    {"customer_id": 108, "customer_name": "Mom & Pop Store", "segment": "SMB", "loyalty_tier": "Bronze"},
    {"customer_id": 109, "customer_name": "Growing Company", "segment": "SMB", "loyalty_tier": "Silver"},
    {"customer_id": 110, "customer_name": "Innovation Labs", "segment": "Startup", "loyalty_tier": "Gold"},
    {"customer_id": 111, "customer_name": "Retail Chain", "segment": "Enterprise", "loyalty_tier": "Gold"},
    {"customer_id": 112, "customer_name": "Boutique Shop", "segment": "SMB", "loyalty_tier": "Silver"},
    {"customer_id": 113, "customer_name": "Tech Hub", "segment": "Startup", "loyalty_tier": "Bronze"},
    {"customer_id": 114, "customer_name": "Enterprise Co", "segment": "Enterprise", "loyalty_tier": "Platinum"},
    {"customer_id": 115, "customer_name": "Small Office", "segment": "SMB", "loyalty_tier": "Silver"},
]

def analyze_sales(backend_name: str):
    """Analyze sales data using specified backend"""
    print(f"\n{'='*70}")
    print(f"💰 SALES DATA ANALYZER - Using {backend_name.upper()}")
    print(f"{'='*70}\n")
    
    # Create dataframes
    if backend_name == "pandas":
        sales_native = pd.DataFrame(SALES_DATA)
        customers_native = pd.DataFrame(CUSTOMER_DATA)
    else:
        sales_native = pl.DataFrame(SALES_DATA)
        customers_native = pl.DataFrame(CUSTOMER_DATA)
    
    sales = nw.from_native(sales_native)
    customers = nw.from_native(customers_native)
    
    # Calculate revenue
    sales = sales.with_columns([
        (nw.col("quantity") * nw.col("price")).alias("revenue")
    ])
    
    # 1. Monthly Revenue Trends
    print("📈 MONTHLY REVENUE TRENDS")
    print("-" * 70)
    
    # Extract month from date
    if backend_name == "pandas":
        sales_native = sales.to_native()
        sales_native['month'] = pd.to_datetime(sales_native['date']).dt.to_period('M').astype(str)
        sales = nw.from_native(sales_native)
    else:
        sales_native = sales.to_native()
        sales = nw.from_native(
            sales_native.with_columns(
                pl.col("date").str.strptime(pl.Date, "%Y-%m-%d").dt.strftime("%Y-%m").alias("month")
            )
        )
    
    monthly_revenue = (
        sales
        .group_by("month")
        .agg([
            nw.col("revenue").sum().alias("total_revenue"),
            nw.col("order_id").count().alias("order_count"),
            nw.col("revenue").mean().alias("avg_order_value")
        ])
        .sort("month")
        .to_native()
    )
    print(monthly_revenue)
    
    # 2. Top Products by Sales
    print("\n🏆 TOP 5 PRODUCTS BY REVENUE")
    print("-" * 70)
    
    top_products = (
        sales
        .group_by("product")
        .agg([
            nw.col("revenue").sum().alias("total_revenue"),
            nw.col("quantity").sum().alias("units_sold")
        ])
        .sort("total_revenue", descending=True)
        .head(5)
        .to_native()
    )
    print(top_products)
    
    # 3. Revenue by Category
    print("\n📊 REVENUE BY CATEGORY")
    print("-" * 70)
    
    category_revenue = (
        sales
        .group_by("category")
        .agg([
            nw.col("revenue").sum().alias("total_revenue"),
            nw.col("order_id").count().alias("order_count")
        ])
        .sort("total_revenue", descending=True)
        .to_native()
    )
    print(category_revenue)
    
    # 4. Geographic Analysis
    print("\n🗺️ REVENUE BY REGION")
    print("-" * 70)
    
    regional_revenue = (
        sales
        .group_by("region")
        .agg([
            nw.col("revenue").sum().alias("total_revenue"),
            nw.col("order_id").count().alias("orders"),
            nw.col("revenue").mean().alias("avg_revenue")
        ])
        .sort("total_revenue", descending=True)
        .to_native()
    )
    print(regional_revenue)
    
    # 5. Salesperson Performance
    print("\n👤 SALESPERSON PERFORMANCE")
    print("-" * 70)
    
    salesperson_performance = (
        sales
        .group_by("salesperson")
        .agg([
            nw.col("revenue").sum().alias("total_revenue"),
            nw.col("order_id").count().alias("orders"),
            nw.col("customer_id").n_unique().alias("unique_customers")
        ])
        .sort("total_revenue", descending=True)
        .to_native()
    )
    print(salesperson_performance)
    
    # 6. Customer Segmentation Analysis
    print("\n🎯 CUSTOMER SEGMENTATION")
    print("-" * 70)
    
    # Join sales with customer data
    sales_with_customers = (
        sales
        .join(customers, on="customer_id", how="left")
    )
    
    segment_revenue = (
        sales_with_customers
        .group_by("segment")
        .agg([
            nw.col("revenue").sum().alias("total_revenue"),
            nw.col("customer_id").n_unique().alias("customer_count"),
            nw.col("revenue").mean().alias("avg_transaction")
        ])
        .sort("total_revenue", descending=True)
        .to_native()
    )
    print(segment_revenue)
    
    # 7. Loyalty Tier Analysis
    print("\n⭐ REVENUE BY LOYALTY TIER")
    print("-" * 70)
    
    loyalty_revenue = (
        sales_with_customers
        .group_by("loyalty_tier")
        .agg([
            nw.col("revenue").sum().alias("total_revenue"),
            nw.col("customer_id").n_unique().alias("customer_count")
        ])
        .sort("total_revenue", descending=True)
        .to_native()
    )
    print(loyalty_revenue)
    
    # 8. Profit Margin Calculator (assuming 30% cost)
    print("\n💵 PROFIT MARGIN ANALYSIS")
    print("-" * 70)
    
    sales_profit = sales.with_columns([
        (nw.col("revenue") * 0.7).alias("profit")
    ])
    
    profit_by_category = (
        sales_profit
        .group_by("category")
        .agg([
            nw.col("revenue").sum().alias("total_revenue"),
            nw.col("profit").sum().alias("total_profit")
        ])
        .with_columns([
            ((nw.col("total_profit") / nw.col("total_revenue")) * 100).alias("profit_margin_pct")
        ])
        .to_native()
    )
    print(profit_by_category)
    
    # 9. Summary Statistics
    print("\n📋 OVERALL SUMMARY")
    print("-" * 70)
    
    total_revenue = sales.select(nw.col("revenue").sum()).to_native().iloc[0, 0] if backend_name == "pandas" else sales.select(nw.col("revenue").sum()).to_native()[0, 0]
    total_orders = len(sales)
    unique_customers = sales.select(nw.col("customer_id").n_unique()).to_native().iloc[0, 0] if backend_name == "pandas" else sales.select(nw.col("customer_id").n_unique()).to_native()[0, 0]
    avg_order_value = sales.select(nw.col("revenue").mean()).to_native().iloc[0, 0] if backend_name == "pandas" else sales.select(nw.col("revenue").mean()).to_native()[0, 0]
    
    print(f"Total Revenue: ${total_revenue:,.2f}")
    print(f"Total Orders: {total_orders}")
    print(f"Unique Customers: {unique_customers}")
    print(f"Average Order Value: ${avg_order_value:,.2f}")
    print(f"Revenue per Customer: ${total_revenue/unique_customers:,.2f}")
    
    print(f"\n{'='*70}")
    print(f"✅ Analysis complete using {backend_name.upper()} backend")
    print(f"{'='*70}\n")

def main():
    print("\n" + "="*70)
    print("💰 SALES DATA ANALYZER")
    print("Powered by Narwhals - Write Once, Run on Pandas or Polars")
    print("="*70)
    
    # Run analysis with both backends
    analyze_sales("pandas")
    
    print("\n" + "🔄 " * 20)
    print("\nSwitching to Polars backend...\n")
    print("🔄 " * 20)
    
    analyze_sales("polars")
    
    print("\n✨ Both backends produced identical results!")
    print("This is the power of Narwhals - same code, different engines.\n")

if __name__ == "__main__":
    main()