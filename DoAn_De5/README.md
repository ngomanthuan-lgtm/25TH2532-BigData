# Do an Big Data - De tai 5: Phan tich lien ket trang Web (web-Google)

- **Du lieu:** `web-Google.txt` (875,713 nodes, 5,105,039 edges - ~67 MB)
- **Cau a (Out-links):** 739,454 trang co lien ket di ra.
- **Cau b (In-links):** 714,545 trang duoc lien ket den. Top 1: Node `537039` (6,326 links).

## So sanh thoi gian thuc thi
| Tac vu | Hadoop MapReduce | Apache Spark (DataFrame) |
| :--- | :---: | :---: |
| Cau a (Out-links) | 46 giay | 17.30 giay |
| Cau b (In-links + Top 20) | 44 giay | 3.73 giay |

![Top 20 In-Links](./results/bieudo_top20_inlinks.png)

![So sanh Hadoop va Spark](./results/bieudo_sosanh_hadoop_spark.png)
