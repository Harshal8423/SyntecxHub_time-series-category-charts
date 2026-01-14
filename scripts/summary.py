def generate_summary(df, output_file):
    total_sales = df['Sales'].sum()
    top_category = df.groupby('Category')['Sales'].sum().idxmax()
    with open(output_file, 'w') as f:
        f.write(f"Total Sales: {total_sales}\n")
        f.write(f"Top Performing Category: {top_category}\n")
        f.write("Charts show time-based trends and category-wise comparison.")