import pandas as pd
import numpy as np

np.random.seed(42)

n = 5000
regions = ['North', 'South', 'East', 'West']
categories = ['Electronics', 'Furniture', 'Clothing', 'Groceries', 'Sports']
segments = ['Consumer', 'Corporate', 'Small Business']

dates = pd.date_range('2024-01-01', '2025-12-31', freq='D')
order_dates = np.random.choice(dates, n)

region_weights = {'North': 1.0, 'South': 0.6, 'East': 1.1, 'West': 0.9}  # South underperforms
category_base_price = {'Electronics': 250, 'Furniture': 400, 'Clothing': 60, 'Groceries': 25, 'Sports': 90}

rows = []
for i in range(n):
    region = np.random.choice(regions)
    category = np.random.choice(categories)
    segment = np.random.choice(segments, p=[0.55, 0.3, 0.15])
    date = pd.Timestamp(order_dates[i])

    base_price = category_base_price[category]
    qty = np.random.randint(1, 8)
    unit_price = base_price * np.random.uniform(0.8, 1.3)

    # South region + Q3 2025 dip (simulate a real business problem)
    seasonal_dip = 0.65 if (region == 'South' and date.year == 2025 and date.quarter == 3) else 1.0
    sales = unit_price * qty * region_weights[region] * seasonal_dip

    cost_ratio = np.random.uniform(0.55, 0.8)
    profit = sales * (1 - cost_ratio)

    rows.append([date, region, category, segment, qty, round(unit_price, 2), round(sales, 2), round(profit, 2)])

df = pd.DataFrame(rows, columns=['OrderDate', 'Region', 'Category', 'Segment', 'Quantity', 'UnitPrice', 'Sales', 'Profit'])
df = df.sort_values('OrderDate').reset_index(drop=True)
df['OrderID'] = ['ORD' + str(1000 + i) for i in range(len(df))]

df.to_csv('/home/claude/sales-performance-analysis/data/sales_data.csv', index=False)
print(df.shape)
print(df.head())
