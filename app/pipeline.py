import time
from pyspark.sql import SparkSession
from quality_checks import validate_orders
from observability import log_event

spark = SparkSession.builder.appName("DQPipeline").getOrCreate()

start = time.time()
df_bronze = spark.read.format("delta").load("data/delta/bronze/orders")
count = df_bronze.count()

result = validate_orders(df_bronze)

if result["success"]:
    df_bronze.write.format("delta").mode("overwrite") \
        .save("data/delta/silver/orders")

    log_event("quality_check", "success", count, time.time() - start)
else:
    log_event("quality_check", "failed", count, time.time() - start)
    raise Exception("Data Quality validation failed")
