import pandas as pd
data = {
    "Нейронні мережі": [85, 92, 78, 65, 90, 74, 88, 55, 97, 70],
    "СШІ":             [88, 95, 72, 70, 88, 80, 91, 60, 99, 75],
}
students = [
    "Генріх", "Аркадій", "Прометей", "Давид", "Єва", "Фрідріх", "Агата", "Генрі", "Айрен", "Джек"
]
df = pd.DataFrame(data, index=students)
df.index.name = "Студент"
print("Таблиця оцінок студентів:")
print(df)
avg = df.mean()
print("\nСередній бал по дисциплінах:")
for discipline, value in avg.items():
    print(f"  {discipline}: {value:.2f}")
