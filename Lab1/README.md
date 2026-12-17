# Lab 1: Cài đặt và vận hành Hadoop

## 1. Môi trường thực hiện
- Hệ điều hành: Ubuntu Linux (GitHub Codespaces)
- Java: OpenJDK 8 (`openjdk-8-jdk`)
- Hadoop: Apache Hadoop 3.2.4 (chế độ Pseudo-distributed)

## 2. Các bước thực hiện chính
1. Cài đặt Java 8 và OpenSSH (`openssh-server`, `openssh-client`), cấu hình SSH không mật khẩu (`localhost`, `0.0.0.0`).
2. Tải và giải nén Hadoop 3.2.4, thiết lập biến môi trường (`JAVA_HOME`, `HADOOP_HOME`, `PATH`).
3. Cấu hình các file hệ thống trong `$HADOOP_HOME/etc/hadoop/` (đã lưu bản sao tại thư mục [`configs/`](./configs)):
   - `core-site.xml`
   - `hdfs-site.xml`
   - `mapred-site.xml`
   - `yarn-site.xml`
4. Định dạng HDFS (`hdfs namenode -format`) và khởi động cụm (`start-dfs.sh`, `start-yarn.sh`).

## 3. Kết quả kiểm tra
- Tiến trình Hadoop đang chạy (`jps`): xem file [`jps_output.txt`](./jps_output.txt).
- Giao diện Web NameNode (HDFS): cổng `9870`.
- Giao diện Web ResourceManager (YARN): cổng `8088`.

![NameNode 9870](./H1.png)

![YARN 8088](./H2.png)

