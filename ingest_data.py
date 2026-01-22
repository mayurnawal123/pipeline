# #!/usr/bin/env python
# # coding: utf-8

# # In[34]:


# import pandas as pd
# from sqlalchemy import create_engine
# from tqdm.auto import tqdm
# import click

# dtype = {
#     "VendorID": "Int64",
#     "passenger_count": "Int64",
#     "trip_distance": "float64",
#     "RatecodeID": "Int64",
#     "store_and_fwd_flag": "string",
#     "PULocationID": "Int64",
#     "DOLocationID": "Int64",
#     "payment_type": "Int64",
#     "fare_amount": "float64",
#     "extra": "float64",
#     "mta_tax": "float64",
#     "tip_amount": "float64",
#     "tolls_amount": "float64",
#     "improvement_surcharge": "float64",
#     "total_amount": "float64",
#     "congestion_surcharge": "float64"
# }

# parse_dates = [
#     "tpep_pickup_datetime",
#     "tpep_dropoff_datetime"
# ]

# import click

# @click.command()
# @click.option('--user', default='root', help='PostgreSQL user')
# @click.option('--password', default='root', help='PostgreSQL password')
# @click.option('--host', default='localhost', help='PostgreSQL host')
# @click.option('--port', default=5432, type=int, help='PostgreSQL port')
# @click.option('--db', default='ny_taxi', help='PostgreSQL database name')
# @click.option('--table', default='yellow_taxi_data', help='Target table name')

# @click.option(
#     '--url',
#     default='https://github.com/DataTalksClub/nyc-tlc-data/releases/download/yellow/yellow_tripdata_2021-01.csv.gz',
#     help='CSV or CSV.GZ URL'
# )
# @click.option('--chunksize', default=100_000, type=int, help='Rows per batch')



# def ingest_data(user, password, host, port, db, table):
#     # Ingestion logic here
#     # Read a sample of the data
#     prefix = 'https://github.com/DataTalksClub/nyc-tlc-data/releases/download/yellow/'
#     # df = pd.read_csv(prefix + 'yellow_tripdata_2021-01.csv.gz', nrows=100)

#     # df = pd.read_csv(
#     # prefix + 'yellow_tripdata_2021-01.csv.gz',
#     # nrows=100,
#     # dtype=dtype,
#     # parse_dates=parse_dates
#     # )
#     engine = create_engine('postgresql://root:root@localhost:5432/ny_taxi')

#     # df.head(n=0).to_sql(name='yellow_taxi_data', con=engine, if_exists='replace')

#     df_iter = pd.read_csv(
#         prefix + 'yellow_tripdata_2021-01.csv.gz',
#         nrows=200,
#         dtype=dtype,
#         parse_dates=parse_dates,
#         iterator=True,
#         chunksize=100
#     )

#     first = True
#     for df_chunk in tqdm(df_iter):

#         if first:
#             # Create table schema (no data)
#             df_chunk.head(0).to_sql(
#                 name="yellow_taxi_data",
#                 con=engine,
#                 if_exists="replace"
#             )
#             first = False
#             print("Table created")

#         # Insert chunk
#         df_chunk.to_sql(
#             name="yellow_taxi_data",
#             con=engine,
#             if_exists="append"
#         )

#         print("Inserted:", len(df_chunk))



#     pass

import pandas as pd
from sqlalchemy import create_engine
from tqdm.auto import tqdm
import click

dtype = {
    "VendorID": "Int64",
    "passenger_count": "Int64",
    "trip_distance": "float64",
    "RatecodeID": "Int64",
    "store_and_fwd_flag": "string",
    "PULocationID": "Int64",
    "DOLocationID": "Int64",
    "payment_type": "Int64",
    "fare_amount": "float64",
    "extra": "float64",
    "mta_tax": "float64",
    "tip_amount": "float64",
    "tolls_amount": "float64",
    "improvement_surcharge": "float64",
    "total_amount": "float64",
    "congestion_surcharge": "float64"
}
parse_dates = ["tpep_pickup_datetime", "tpep_dropoff_datetime"]

@click.command()
@click.option('--user', default='root', help='PostgreSQL user')
@click.option('--password', default='root', help='PostgreSQL password')
@click.option('--host', default='localhost', help='PostgreSQL host')
@click.option('--port', default=5432, type=int, help='PostgreSQL port')
@click.option('--db', default='ny_taxi', help='PostgreSQL database name')
@click.option('--table', default='yellow_taxi_data', help='Target table name')
@click.option(
    '--url',
    default='https://github.com/DataTalksClub/nyc-tlc-data/releases/download/yellow/yellow_tripdata_2021-01.csv.gz',
    help='CSV or CSV.GZ URL'
)
@click.option('--chunksize', default=100_000, type=int, help='Rows per batch')
def ingest_data(user, password, host, port, db, table, url, chunksize):
    engine = create_engine(f'postgresql://{user}:{password}@{host}:{port}/{db}')

    df_iter = pd.read_csv(
        url,
        iterator=True,
        chunksize=chunksize,
        dtype=dtype,
        parse_dates=parse_dates
    )

    # 1) Create table schema from first chunk (replace)
    first_chunk = next(df_iter)
    first_chunk.head(0).to_sql(name=table, con=engine, if_exists="replace", index=False)

    # 2) Insert first chunk (append)
    first_chunk.to_sql(name=table, con=engine, if_exists="append", index=False)

    # 3) Insert remaining chunks
    for df_chunk in tqdm(df_iter, desc="Ingesting"):
        df_chunk.to_sql(name=table, con=engine, if_exists="append", index=False)

    print("Done.")

if __name__ == "__main__":
    ingest_data()


