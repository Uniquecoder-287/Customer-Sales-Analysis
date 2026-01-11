import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

# --- Configuration & Setup ---
sns.set_style("whitegrid")

# --- Day 1 & 2: Data Loading & Cleaning ---
def load_and_clean_data():
    # Load Data
    sales_df = pd.read_csv('../data/sales_data.csv')
    churn_df = pd.read_csv('../data/customer_churn.csv')

    # Convert Date
    sales_df['Date'] = pd.to_datetime(sales_df['Date'])
    
    # VALIDATION: Check for consistency in Sales Calculation
    calculated_total = sales_df['Quantity'] * sales_df['Price']
    discrepancy = (sales_df['Total_Sales'] - calculated_total).abs().sum()
    if discrepancy == 0:
        print("✅ Data Validation Passed: Total_Sales matches Quantity * Price")
    else:
        print(f"⚠️ Data Validation Warning: Discrepancy of {discrepancy} found")

    return sales_df, churn_df

# --- Day 5: Advanced Merging (Handling ID Mismatch Edge Case) ---
def merge_datasets(sales_df, churn_df):
    # Extract numeric part from IDs to enable joining
    # Edge Case: 'CUST001' vs 'C00001' -> We extract '1'
    sales_df['join_id'] = sales_df['Customer_ID'].str.extract('(\d+)').astype(int)
    churn_df['join_id'] = churn_df['CustomerID'].str.extract('(\d+)').astype(int)
    
    # Merge: Left join to keep all sales records
    merged_df = pd.merge(sales_df, churn_df, on='join_id', how='left')
    
    print(f"Merge Status: {merged_df['CustomerID'].notnull().sum()}/{len(sales_df)} customers matched.")
    return merged_df

# --- Day 3 & 4: Analysis & Aggregations ---
def perform_analysis(df):
    # 1. Top Customers
    top_customers = df.groupby('Customer_ID')['Total_Sales'].sum().sort_values(ascending=False).head(5)
    
    # 2. Regional Sales
    region_sales = df.groupby('Region')['Total_Sales'].sum().sort_values(ascending=False)
    
    # 3. Monthly Trends
    df['Month'] = df['Date'].dt.to_period('M')
    monthly_sales = df.groupby('Month')['Total_Sales'].sum()
    
    # 4. Product Performance
    product_sales = df.groupby('Product')['Total_Sales'].sum().sort_values(ascending=False)
    
    return top_customers, region_sales, monthly_sales, product_sales

# --- Day 6: Dashboard Creation ---

def create_visualizations(monthly_sales, region_sales, product_sales, merged_df):
    # 1. Define and Create the output directory
    base_dir = os.path.dirname(os.path.abspath(__file__))
    output_dir = os.path.join(base_dir, '..', 'reports', 'figures')
    
    # This line creates 'reports' and 'figures' if they don't exist
    os.makedirs(output_dir, exist_ok=True)

    # 2. Sales Trend
    plt.figure(figsize=(10, 5))
    monthly_sales.plot(kind='line', marker='o', color='#2E86C1', linewidth=2)
    plt.title('Monthly Sales Trend (2024)', fontsize=14)
    plt.ylabel('Total Revenue ($)')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    
    # Save using the absolute path we created
    plt.savefig(os.path.join(output_dir, 'sales_trend.png'))
    
    # ... repeat the os.path.join(output_dir, 'filename.png') for other plots

    # 3. Churn Risk Analysis (Scatter)
    plt.figure(figsize=(8, 6))
    sns.scatterplot(data=merged_df, x='Tenure', y='Total_Sales', hue='Churn', 
                    palette={0:'green', 1:'red'}, s=100, alpha=0.7)
    plt.title('High Value Customers vs. Churn Risk', fontsize=14)
    plt.xlabel('Customer Tenure (Months)')
    plt.tight_layout()
    plt.savefig('../reports/figures/churn_analysis.png')

# --- Execution ---
sales_df, churn_df = load_and_clean_data()
merged_df = merge_datasets(sales_df, churn_df)
top_cust, region_sales, monthly_sales, prod_sales = perform_analysis(sales_df)
create_visualizations(monthly_sales, region_sales, prod_sales, merged_df)

# Output Key Metrics for Report
print(f"\nTotal Revenue: ${sales_df['Total_Sales'].sum():,.2f}")
print(f"Top Customer: {top_cust.index[0]} (${top_cust.values[0]:,.2f})")
print(f"Best Selling Product: {prod_sales.index[0]}")