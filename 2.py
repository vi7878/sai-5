import pandas as pd

K = 6

data = {
    "НМ": [85, 92, 78, 65, 90, 74],
    "СШІ":             [88, 95, 72, 70, 88, 80],
    "ПОП":      [76, 89, 85, 60, 94, 71],
    "КМ":          [91, 87, 80, 68, 83, 77],
}

students = [f"Студент {i+1}" for i in range(K)]

df = pd.DataFrame(data, index=students)

print(f"DataFrame з оцінками {K} студентів:")
print(df)
print(f"\nРозмір таблиці: {df.shape[0]} рядки × {df.shape[1]} стовпці")
print(f"\nДисципліни: {list(df.columns)}")
