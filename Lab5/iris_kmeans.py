import numpy as np
from sklearn import datasets
from sklearn.cluster import KMeans as SklearnKMeans
from pyspark.sql import SparkSession
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.clustering import KMeans as SparkKMeans

# 1. Xuất dữ liệu Iris ra file CSV để Spark đọc trực tiếp (tránh lỗi Python 3.14)
iris = datasets.load_iris()
labels = [iris.target_names[i] for i in iris.target]
with open("iris.data", "w") as f:
    for row, lbl in zip(iris.data, labels):
        f.write(f"{row[0]},{row[1]},{row[2]},{row[3]},Iris-{lbl}\n")

# 2. Khởi tạo Spark Session và đọc dữ liệu
spark = SparkSession.builder.appName("Distributed KMeans Example").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

cols = ['sepal-length', 'sepal-width', 'petal-length', 'petal-width', 'label']
iris_data = spark.read.csv("iris.data", header=False, inferSchema=True).toDF(*cols)
print("First 10 rows:")
iris_data.show(10)

# 3. Tạo vector đặc trưng
assembler = VectorAssembler(inputCols=['sepal-length', 'sepal-width', 'petal-length', 'petal-width'], outputCol="features")
irisFeatures = assembler.transform(iris_data)
irisFeatures.show(5)

# 4. Huấn luyện mô hình K-means với PySpark (K=3)
kmeans = SparkKMeans().setK(3).setSeed(0)
model = kmeans.fit(irisFeatures)

centers = model.clusterCenters()
np.set_printoptions(precision=2)
print("Centers learned by Spark ML:")
for center in centers:
    print(center)

spark.stop()

# 5. So sánh với Scikit-learn
np.random.seed(0)
sk_kmeans = SklearnKMeans(n_clusters=3, random_state=0).fit(iris.data)
print("\nCenters learned by scikit-learn:")
print(sk_kmeans.cluster_centers_)
