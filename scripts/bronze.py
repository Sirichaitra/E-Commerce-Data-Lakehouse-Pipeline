import os

from config import *

from utils import *


# ==========================================================
# LOAD CSV
# ==========================================================

def load_csv(spark, file_name):

    file_path = os.path.join(DATA_FOLDER, file_name)

    df = (

        spark.read

        .option("header", True)

        .option("inferSchema", True)

        .csv(file_path)

    )

    return df


# ==========================================================
# WRITE DELTA
# ==========================================================

def write_delta(df, table_name, logger):

    destination = os.path.join(BRONZE_FOLDER, table_name)

    create_directory(destination)

    logger.info(f"Writing {table_name}")

    (

        df.write

        .format("delta")

        .mode("overwrite")

        .save(destination)

    )

    logger.info(f"{table_name} completed")


# ==========================================================
# MAIN
# ==========================================================

def main():

    logger = get_logger()

    spark = create_spark()

    create_directory(BRONZE_FOLDER)

    logger.info("Creating Bronze Layer")

    for table_name, file_name in DATASETS.items():

        logger.info(f"Loading {table_name}")

        df = load_csv(spark, file_name)

        write_delta(df, table_name, logger)

    logger.info("Bronze Layer Completed")

    spark.stop()


if __name__ == "__main__":

    main()