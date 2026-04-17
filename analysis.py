import pandas as pd
from sqlalchemy import create_engine


username = 'postgres'          
password = 'root'     
host = 'localhost'
port = '5432'
database = 'customer_behavior'


df = pd.read_csv('customer_shopping_behavior.csv')


df['Review Rating'] = df.groupby('Category')['Review Rating'] \
                        .transform(lambda x: x.fillna(x.median()))


df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(' ', '_')


df = df.rename(columns={'purchase_amount_(usd)': 'purchase_amount'})


labels = ["Young_Adult", "Adult", "Middle_Aged", "Senior"]
df["age_group"] = pd.qcut(df["age"], q=4, labels=labels, duplicates='drop')

frequency_mapping = {
    'Fortnightly': 14,
    'Monthly': 30,
    'Quarterly': 90,
    'Semi-Annually': 180,
    'Annually': 365,
    'Weekly': 7,
    'Every 3 months': 90,
    'Bi-Weekly': 14
}

df['purchase_frequency_days'] = df['frequency_of_purchases'].map(frequency_mapping)


df = df.drop(columns=['promo_code_used'], errors='ignore')

print("Columns:", df.columns)


engine = create_engine(
    f'postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}'
)


table_name = 'customer'

try:
    df.to_sql(table_name, engine, if_exists='replace', index=False)
    print(f" Data inserted into '{table_name}' table in '{database}' database.")
except Exception as e:
    print(" Error:", e)