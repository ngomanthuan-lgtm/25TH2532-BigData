from pyspark.sql import SparkSession
from pyspark.sql.functions import explode, split, lower, col

spark = SparkSession.builder.appName("Lab4_WordCount").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

df = spark.read.text("sample_spark.txt")

counts = (df.select(explode(split(lower(col("value")), " ")).alias("word"))
            .groupBy("word")
            .count()
            .orderBy(col("count").desc()))

print("=== KET QUA DEM TU BANG PYSPARK ===")
counts.show(truncate=False)

spark.stop()
