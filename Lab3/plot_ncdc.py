import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('part-00000', delimiter='\t', header=None, names=['year', 'max', 'min', 'avg'])
plt.figure(figsize=(10, 5))
plt.plot(df['year'], df['max'] / 10, marker='o', color='red', label='Cao nhất')
plt.plot(df['year'], df['min'] / 10, marker='o', color='green', label='Thấp nhất')
plt.plot(df['year'], df['avg'] / 10, marker='o', color='blue', label='Trung bình')
plt.title('Nhiệt độ cao nhất, thấp nhất và trung bình theo từng năm')
plt.xlabel('Năm')
plt.ylabel('Nhiệt độ (°C)')
plt.legend()
plt.grid(True)
plt.savefig('bieudo_lab3.png')
print("Da luu bieu do thanh cong!")
