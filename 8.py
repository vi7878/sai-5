import pandas as pd
K = 4
TARGET_MONTH = "Липень"
months  = ["Червень", "Червень", "Червень",
           "Липень",  "Липень",  "Липень",
           "Серпень", "Серпень", "Серпень"]
ponds   = ["Озеро Тихе",  "Річка Рось",   "Ставок Лісний",
           "Річка Рось",  "Озеро Тихе",   "Водосховище",
           "Ставок Лісний","Водосховище",  "Озеро Тихе"]
fish    = [12, 8, 5, 15, 10, 20, 7, 18, 9]
index = pd.MultiIndex.from_arrays(
    [months, ponds],
    names=["Місяць", "Водойма"]
)
df = pd.DataFrame({"Кількість риби": fish}, index=index)
print("=" * 50)
print("         ЖУРНАЛ РИБОЛОВЛІ (Літо)")
print("=" * 50)
print(df)
print(f"\nПерші {K} записи таблиці:")
print(df.head(K))
stats = df["Кількість риби"].agg(["mean", "min", "max"])
print("\nЗагальна статистика за все літо:")
print(f"  Середнє: {stats['mean']:.1f} риб")
print(f"  Мінімум: {stats['min']} риб")
print(f"  Максимум: {stats['max']} риб")
month_total = df.loc[TARGET_MONTH, "Кількість риби"].sum()
print(f"\nСумарний вилов за місяць «{TARGET_MONTH}»: {month_total} риб")
print("\nДеталі по водоймах за цей місяць:")
print(df.loc[TARGET_MONTH])
