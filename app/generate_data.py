import random
from datetime import datetime, timedelta
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("GenerateData").getOrCreate()

data = []
for i in range(100):
    data.append((
        i if random.random() > 0.05 else None,  # dados sujos
        random.randint(1, 50),
        random.randint(1, 20),
        random.choice([10, 20, -5, None]),
        datetime.now() - timedelta(days=random.randint(0, 5))
    ))

df = spark.createDataFrame(
    data,
    ["order_id", "user_id", "product_id", "amount", "event_date"]
)

df.write.format("delta").mode("overwrite").save("data/delta/bronze/orders")
