import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv("Chocolate Sales.csv")
print(df.head(3))
print(df.info())

df.columns = df.columns.astype(str).str.strip().str.lower().str.replace(" ","_")
print(df.columns)

df=df.drop_duplicates()

#highest sales according to the country
high_sale_by_country=df['amount'].groupby(df['country']).mean().idxmax()
high_sale_amount=df['amount'].groupby(df['country']).mean().max()
print(f"Highest sales done by {high_sale_by_country} is ${high_sale_amount}")

#highest sales according to the product
high_sale_by_product=df['amount'].groupby(df['product']).mean().idxmax()
high_sale_amount_pr=df['amount'].groupby(df['product']).mean().max()
print(f"Highest sales done by {high_sale_by_product} is ${high_sale_amount_pr}")

#top 5 countries with highest sales
print("Top 5 countries with highest sales:")
top_5_countries=df['amount'].groupby(df['country']).mean().sort_values(ascending=False).head(5)
print(top_5_countries)

#top 5 products with highest sales
print("Top 5 products with highest sales:")
top_5_prod=df['amount'].groupby(df['product']).mean().sort_values(ascending=False).head(5)
print(top_5_prod)

#how many boxes of chocolate sold in each country
print("Number of boxes of chocolate sold in each country:")
boxes_sold_by_country=df['boxes_shipped'].groupby(df['country']).sum()
print(boxes_sold_by_country)

#on which date the highest sales were made
highest_sales_date=df['amount'].groupby(df['date']).sum().idxmax()
print(f"The highest sales were made on {highest_sales_date}")

#highest sales done by which salesperson
high_sale_by_salesperson=df['amount'].groupby(df['sales_person']).mean().idxmax()
high_sale_amount_salesperson=df['amount'].groupby(df['sales_person']).mean().max()
print(f"Highest sales done by {high_sale_by_salesperson} is ${high_sale_amount_salesperson}")

#does product type affect sales amount
sns.lineplot(x='product',y='amount',data=df)
plt.xticks(rotation=45)
plt.title("Product Type vs Sales Amount")
plt.xlabel("Product Type")
plt.ylabel("Sales Amount")
# plt.show()

#product with lowest sales
low_sale_by_product=df['amount'].groupby(df['product']).mean().idxmin()
low_sale_amount_pr=df['amount'].groupby(df['product']).mean().min()
print(f"Lowest sales done by {low_sale_by_product} is ${low_sale_amount_pr}")