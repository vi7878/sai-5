import pandas as pd
data = {
    "Товар": [
        "Ноутбук", "Телефон", "Планшет", "Навушники",
        "Клавіатура", "Мишка", "Монітор", "USB-хаб",
        "Веб-камера", "Принтер"
    ],
    "Ціна (грн)": [25000, 12000, 8500, 1200, 950, 450, 7800, 600, 2300, 4500],
    "Категорія":  [
        "Комп'ютери", "Мобільні", "Мобільні", "Аудіо",
        "Периферія", "Периферія", "Монітори", "Аксесуари",
        "Периферія", "Офіс"
    ],
}
df = pd.DataFrame(data)
print("Вихідна таблиця товарів:")
print(df.to_string(index=False))
df_sorted = df.sort_values(by="Ціна (грн)", ascending=True).reset_index(drop=True)
df_sorted.index = df_sorted.index + 1
df_sorted.index.name = "№"
print("\nТаблиця після сортування за ціною (зростання):")
print(df_sorted)
