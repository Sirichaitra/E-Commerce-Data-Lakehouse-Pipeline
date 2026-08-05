import os
import logging

from pyspark.sql import SparkSession
from delta import configure_spark_with_delta_pip

from config import *


# ==========================================================
# LOGGER
# ==========================================================

def get_logger():

    logger = logging.getLogger("Lakehouse")

    logger.setLevel(logging.INFO)

    if not logger.handlers:

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        )

        console = logging.StreamHandler()

        console.setFormatter(formatter)

        logger.addHandler(console)

    return logger


# ==========================================================
# CREATE SPARK SESSION
# ==========================================================

def create_spark():

    builder = (

        SparkSession.builder

        .appName("Ecommerce Lakehouse")

        .master("local[*]")

        .config("spark.driver.host", "127.0.0.1")

        .config("spark.driver.bindAddress", "127.0.0.1")

        .config(
            "spark.sql.extensions",
            "io.delta.sql.DeltaSparkSessionExtension"
        )

        .config(
            "spark.sql.catalog.spark_catalog",
            "org.apache.spark.sql.delta.catalog.DeltaCatalog"
        )

    )

    spark = configure_spark_with_delta_pip(builder).getOrCreate()

    spark.sparkContext.setLogLevel("ERROR")

    return spark


# ==========================================================
# DIRECTORY CREATION
# ==========================================================

def create_directory(path):

    if not os.path.exists(path):

        os.makedirs(path)


# ==========================================================
# CREATE PROJECT DIRECTORIES
# ==========================================================

def create_project_structure():

    directories = [

        BRONZE_DIR,

        SILVER_DIR,

        GOLD_DIR,

        OUTPUT_DIR,

        LOG_DIR

    ]

    for directory in directories:

        create_directory(directory)


# ==========================================================
# READ CSV
# ==========================================================

def read_csv(spark, file_path):

    return (

        spark.read

        .option("header", True)

        .option("inferSchema", True)

        .csv(file_path)

    )


# ==========================================================
# WRITE DELTA
# ==========================================================

def write_delta(df, output_path):

    (

        df.write

        .format("delta")

        .mode("overwrite")

        .save(output_path)

    )


# ==========================================================
# READ DELTA
# ==========================================================

def read_delta(spark, input_path):

    return (

        spark.read

        .format("delta")

        .load(input_path)

    )


# ==========================================================
# DISPLAY INFO
# ==========================================================

def dataframe_info(df):

    print("=" * 60)

    print(f"Rows    : {df.count()}")

    print(f"Columns : {len(df.columns)}")

    df.printSchema()