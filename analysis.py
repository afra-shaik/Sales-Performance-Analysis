import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style('whitegrid')
plt.rcParams['figure.dpi'] = 100

df = pd.read_csv('data/sales_data.csv', parse_dates=['OrderDate'])
df['Year'] = df['OrderDate'].dt.year
df['Quarter'] = df['OrderDate'].dt.to_period('Q').astype(str)
df['Month'] = df['OrderDate'].dt.to_period('M').astype(str)

# ---------- 1. Overall KPIs ----------
total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
avg_order_value = df['Sales'].mean()
profit_margin = total_profit / total_sales * 100
print(f"Total Sales: ₹{total_sales:,.0f}")
print(f"Total Profit: ₹{total_profit:,.0f}")
print(f"Avg Order Value: ₹{avg_order_value:,.0f}")
print(f"Profit Margin: {profit_margin:.1f}%")

# ---------- 2. Sales trend by quarter ----------
qtr_sales = df.groupby('Quarter')['Sales'].sum().reset_index()
plt.figure(figsize=(10, 5))
sns.lineplot(data=qtr_sales, x='Quarter', y='Sales', marker='o', linewidth=2.5)
plt.title('Quarterly Sales Trend (2024-2025)', fontsize=13, fontweight='bold')
plt.ylabel('Total Sales (₹)')
plt.xlabel('')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('images/01_quarterly_sales_trend.png')
plt.close()

# ---------- 3. Sales by region ----------
region_sales = df.groupby('Region')['Sales'].sum().sort_values(ascending=False).reset_index()
plt.figure(figsize=(8, 5))
sns.barplot(data=region_sales, x='Region', y='Sales', palette='viridis')
plt.title('Total Sales by Region', fontsize=13, fontweight='bold')
plt.ylabel('Total Sales (₹)')
plt.tight_layout()
plt.savefig('images/02_sales_by_region.png')
plt.close()

# ---------- 4. Region performance by quarter (spot the dip) ----------
region_qtr = df.groupby(['Quarter', 'Region'])['Sales'].sum().reset_index()
plt.figure(figsize=(11, 6))
sns.lineplot(data=region_qtr, x='Quarter', y='Sales', hue='Region', marker='o', linewidth=2)
plt.title('Regional Sales Trend by Quarter', fontsize=13, fontweight='bold')
plt.ylabel('Total Sales (₹)')
plt.xlabel('')
plt.xticks(rotation=45)
plt.legend(title='Region')
plt.tight_layout()
plt.savefig('images/03_regional_trend.png')
plt.close()

# ---------- 5. Category performance ----------
cat_sales = df.groupby('Category').agg(Sales=('Sales', 'sum'), Profit=('Profit', 'sum')).reset_index()
cat_sales['Margin%'] = (cat_sales['Profit'] / cat_sales['Sales'] * 100).round(1)
cat_sales = cat_sales.sort_values('Sales', ascending=False)
plt.figure(figsize=(9, 5))
sns.barplot(data=cat_sales, x='Category', y='Sales', palette='mako')
plt.title('Sales by Product Category', fontsize=13, fontweight='bold')
plt.ylabel('Total Sales (₹)')
plt.tight_layout()
plt.savefig('images/04_sales_by_category.png')
plt.close()

# ---------- 6. Customer segment mix ----------
segment_sales = df.groupby('Segment')['Sales'].sum()
plt.figure(figsize=(7, 7))
plt.pie(segment_sales, labels=segment_sales.index, autopct='%1.1f%%', startangle=90,
        colors=sns.color_palette('pastel'))
plt.title('Sales Share by Customer Segment', fontsize=13, fontweight='bold')
plt.tight_layout()
plt.savefig('images/05_segment_mix.png')
plt.close()

# ---------- Insight calc: South Q3 2025 drop ----------
south_q3_2025 = df[(df['Region'] == 'South') & (df['Quarter'] == '2025Q3')]['Sales'].sum()
south_q2_2025 = df[(df['Region'] == 'South') & (df['Quarter'] == '2025Q2')]['Sales'].sum()
south_drop_pct = (south_q2_2025 - south_q3_2025) / south_q2_2025 * 100
print(f"\nSouth region Q2 2025 sales: ₹{south_q2_2025:,.0f}")
print(f"South region Q3 2025 sales: ₹{south_q3_2025:,.0f}")
print(f"Drop: {south_drop_pct:.1f}%")

print("\nCategory margins:\n", cat_sales)
print("\nRegion totals:\n", region_sales)

# Save summary table for README
with open('data/summary_stats.txt', 'w') as f:
    f.write(f"Total Sales: Rs {total_sales:,.0f}\n")
    f.write(f"Total Profit: Rs {total_profit:,.0f}\n")
    f.write(f"Profit Margin: {profit_margin:.1f}%\n")
    f.write(f"South Q3 2025 drop vs Q2 2025: {south_drop_pct:.1f}%\n")
