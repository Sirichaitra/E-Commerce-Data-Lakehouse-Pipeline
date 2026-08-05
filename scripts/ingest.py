from pyspark.sql import SparkSession
import os
from config import DATA_FOLDER


# ==========================================================
# Create Spark Session
# ==========================================================

from pyspark.sql import SparkSession

def create_spark():

    spark = (
        SparkSession.builder
        .appName("Ecommerce Lakehouse Pipeline")
        .master("local[*]")
        .config("spark.driver.host", "127.0.0.1")
        .config("spark.driver.bindAddress", "127.0.0.1")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("ERROR")

    return spark


# ==========================================================
# Read CSV
# ==========================================================

def load_dataset(spark, filename):

    path = os.path.join(DATA_FOLDER, filename)

    df = (
        spark.read
        .option("header", True)
        .option("inferSchema", True)
        .csv(path)
    )

    return df


# ==========================================================
# Main Program
# ==========================================================

def main():

    spark = create_spark()

    datasets = {

        "Customers": "olist_customers_dataset.csv",

        "Orders": "olist_orders_dataset.csv",

        "Order Items": "olist_order_items_dataset.csv",

        "Payments": "olist_order_payments_dataset.csv",

        "Products": "olist_products_dataset.csv",

        "Sellers": "olist_sellers_dataset.csv",

        "Reviews": "olist_order_reviews_dataset.csv",

        "Geolocation": "olist_geolocation_dataset.csv",

        "Category Translation": "product_category_name_translation.csv"

    }

    for name, file in datasets.items():

        print("\n" + "=" * 60)
        print(f"{name}")
        print("=" * 60)

        df = load_dataset(spark, file)

        print("Rows :", df.count())
        print("Columns :", len(df.columns))

        df.printSchema()

    spark.stop()


if __name__ == "__main__":
    main()