import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import webbrowser
import os
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

# 1. Load the data directly from your Excel file
excel_file = "task4.xlsx"

try:
    # Read the first sheet of your task4.xlsx file
    df = pd.read_excel(excel_file)
    print(f"Successfully loaded {excel_file}!")
    print(f"Total Customer Records Found: {len(df)}\n")
except FileNotFoundError:
    print(f"❌ Error: Could not find '{excel_file}' in this folder.")
    print("Please make sure your Excel file is saved in the exact same directory as this Python script.")
    exit()

# 2. Extract specific funnel and channel metrics from your file
total_web_visits = int(df['NumWebVisitsMonth'].sum())
store_purchases = int(df['NumStorePurchases'].sum())
web_purchases = int(df['NumWebPurchases'].sum())
catalog_purchases = int(df['NumCatalogPurchases'].sum())

# Create a clean DataFrame structured for a funnel layout
funnel_data = pd.DataFrame({
    'Stage': ['Monthly Web Traffic', 'In-Store Purchases', 'Web Store Purchases', 'Catalog Purchases'],
    'Volume': [total_web_visits, store_purchases, web_purchases, catalog_purchases]
}).sort_values(by='Volume', ascending=False)

print("--- Data Summary Calculated from task4.xlsx ---")
print(funnel_data.to_string(index=False))

# Calculate and show the correlation insight mentioned in your report
correlation = df['NumWebVisitsMonth'].corr(df['NumWebPurchases'])
print(f"\nCorrelation between Web Visits and Web Purchases: {correlation:.4f}")
print("------------------------------------------------")

# ==========================================
# METHOD A: Interactive Plotly Funnel Chart
# ==========================================
print("\nGenerating interactive Plotly Funnel in your web browser...")
fig = px.funnel(
    funnel_data, 
    x='Volume', 
    y='Stage', 
    title='Marketing Campaign Funnel Performance (Excel Data)',
    color='Stage',
    color_discrete_sequence=['#1a365d', '#2b6cb0', '#4a5568', '#718096']
)

fig.update_layout(
    font=dict(family="Arial", size=14),
    title_font=dict(size=20, color='#1a365d')
)

# Save and open via your web browser
html_filename = "marketing_funnel_from_excel.html"
fig.write_html(html_filename)
webbrowser.open('file://' + os.path.realpath(html_filename))


# ==========================================
# METHOD B: Static Fallback Pop-up (Matplotlib)
# ==========================================
print("Launching local pop-up chart window...")
plt.figure(figsize=(10, 6))
sns.set_theme(style="whitegrid")

# Create horizontal bar plot representing the funnel
ax = sns.barplot(
    x='Volume', 
    y='Stage', 
    data=funnel_data, 
    palette=['#1a365d', '#2b6cb0', '#4a5568', '#718096']
)

# Render numeric count data labels inside the funnel blocks
for p in ax.patches:
    width = p.get_width()
    ax.text(
        width - 1200, 
        p.get_y() + p.get_height() / 2, 
        f'{int(width):,}', 
        ha='center', 
        va='center', 
        color='white', 
        fontweight='bold', 
        fontsize=12
    )

plt.title('Marketing Pipeline Funnel Analysis (Excel Metric Source)', fontsize=15, fontweight='bold', pad=15, color='#1a365d')
plt.xlabel('Total Volume Counts', fontsize=12, fontweight='bold')
plt.ylabel('Conversion Funnel Stages', fontsize=12, fontweight='bold')
plt.tight_layout()

plt.show()
