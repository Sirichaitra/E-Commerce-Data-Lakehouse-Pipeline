import os

# ==========================================================
# PROJECT ROOT
# ==========================================================

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ==========================================================
# DATA DIRECTORIES
# ==========================================================

DATA_DIR = os.path.join(PROJECT_ROOT, "data")

BRONZE_DIR = os.path.join(PROJECT_ROOT, "bronze")

SILVER_DIR = os.path.join(PROJECT_ROOT, "silver")

GOLD_DIR = os.path.join(PROJECT_ROOT, "gold")

OUTPUT_DIR = os.path.join(PROJECT_ROOT, "output")

LOG_DIR = os.path.join(PROJECT_ROOT, "logs")

SQL_DIR = os.path.join(PROJECT_ROOT, "sql")


# ==========================================================
# DATASETS
# ==========================================================

DATASETS = {

    "customers": "olist_customers_dataset.csv",

    "orders": "olist_orders_dataset.csv",

    "order_items": "olist_order_items_dataset.csv",

    "payments": "olist_order_payments_dataset.csv",

    "products": "olist_products_dataset.csv",

    "reviews": "olist_order_reviews_dataset.csv",

    "sellers": "olist_sellers_dataset.csv",

    "geolocation": "olist_geolocation_dataset.csv",

    "category_translation": "product_category_name_translation.csv"

}


# ==========================================================
# BRONZE TABLES
# ==========================================================

BRONZE_TABLES = list(DATASETS.keys())


# ==========================================================
# SILVER TABLES
# ==========================================================

SILVER_TABLES = list(DATASETS.keys())


# ==========================================================
# GOLD TABLES
# ==========================================================

GOLD_TABLES = [

    "dim_customers",

    "dim_products",

    "dim_sellers",

    "dim_date",

    "fact_sales"

]