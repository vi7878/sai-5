import pandas as pd
df = pd.read_csv("education.csv")
rows, cols = df.shape
print(f"\nКількість рядків і стовпців: {df.shape}")
print(f"  Рядків : {rows}")
print(f"  Стовпців: {cols}")
