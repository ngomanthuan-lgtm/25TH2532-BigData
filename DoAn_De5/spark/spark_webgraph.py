import time
from pyspark.sql import SparkSession, functions as F
spark = SparkSession.builder.appName("WebGraph_De5").master("local[*]").getOrCreate()
spark.sparkContext.setLogLevel("WARN")
raw = spark.read.text("DoAn_De5/data/web-Google.txt")
edges = raw.filter(~F.col("value").startswith("#") & (F.trim(F.col("value")) != ""))
edges = edges.select(
    F.split(F.trim(F.col("value")), r"\s+").getItem(0).alias("src"),
    F.split(F.trim(F.col("value")), r"\s+").getItem(1).alias("dst")
).cache()
t1 = time.time()
out_df = edges.groupBy("src").count()
n_out = out_df.count()
top_out = out_df.orderBy(F.desc("count")).limit(20).collect()
t_a = time.time() - t1
t2 = time.time()
in_df = edges.groupBy("dst").count()
n_in = in_df.count()
top_in = in_df.orderBy(F.desc("count")).limit(20).collect()
t_b = time.time() - t2
with open("DoAn_De5/results/spark_time.txt", "w") as f:
    f.write(f"Cau a: {t_a:.2f}s (nodes={n_out})\nCau b: {t_b:.2f}s (nodes={n_in})\n")
with open("DoAn_De5/results/spark_cau_b_top20.txt", "w") as f:
    for r in top_in: f.write(f"{r['dst']}\t{r['count']}\n")
print(f"Spark Cau a: {t_a:.2f}s | nodes={n_out}\nSpark Cau b: {t_b:.2f}s | nodes={n_in}")
for i, r in enumerate(top_in, 1): print(f"{i:2d}. Node {r['dst']}: {r['count']}")
spark.stop()
