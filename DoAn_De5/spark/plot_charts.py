import matplotlib.pyplot as plt
nodes, counts = [], []
with open("DoAn_De5/results/spark_cau_b_top20.txt") as f:
    for line in f:
        n, c = line.strip().split("\t")
        nodes.append(f"Node {n}")
        counts.append(int(c))
plt.figure(figsize=(10, 6))
bars = plt.barh(nodes[::-1], counts[::-1], color="#2b7bba")
plt.bar_label(bars, padding=3, fontsize=9)
plt.xlabel("Number of In-Links")
plt.title("Top 20 Web Pages Most Linked To (web-Google)")
plt.tight_layout()
plt.savefig("DoAn_De5/results/bieudo_top20_inlinks.png", dpi=150)
plt.close()
import numpy as np
labels = ["Cau a (Out-links)", "Cau b (In-links)"]
hadoop_t, spark_t = [46.0, 44.0], [17.30, 3.73]
x, w = np.arange(len(labels)), 0.35
fig, ax = plt.subplots(figsize=(7, 5))
b1 = ax.bar(x - w/2, hadoop_t, w, label="Hadoop MapReduce", color="#e67e22")
b2 = ax.bar(x + w/2, spark_t, w, label="Apache Spark (RAM)", color="#27ae60")
ax.bar_label(b1, fmt="%.1fs", padding=3)
ax.bar_label(b2, fmt="%.2fs", padding=3)
ax.set_xticks(x); ax.set_xticklabels(labels)
ax.set_ylabel("Execution Time (seconds)")
ax.set_title("Hadoop MapReduce vs Apache Spark Performance")
ax.legend(); plt.tight_layout()
plt.savefig("DoAn_De5/results/bieudo_sosanh_hadoop_spark.png", dpi=150)
