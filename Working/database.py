import pandas as pd
from sqlalchemy import create_engine


username = "postgres"
password = "admin"
host = "localhost"
port = "5432"
database = "sales_analytics"


connection_string = (
    f"postgresql+psycopg2://{username}:{password}"
    f"@{host}:{port}/{database}"
)

engine = create_engine(connection_string)


# Read processed data
df = pd.read_csv("data/processed/sales_cleaned.csv")

print("Processed data loaded.")
print("Rows:", len(df))


# Load data into PostgreSQL
df.to_sql(
    "sales",
    engine,
    if_exists="replace",
    index=False
)

print("Data successfully loaded into PostgreSQL!")