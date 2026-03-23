from pathlib import Path
import json

import pandas as pd
import matplotlib.pyplot as plt


# 1. Находим папку, где лежит этот файл
project_folder = Path(__file__).parent

# 2. Указываем путь к JSON-файлу с событиями
json_file = project_folder / "events.json"

# 3. Открываем JSON-файл и загружаем данные в переменную data
with open(json_file, "r", encoding="utf-8") as file:
    data = json.load(file)

# 4. Из списка событий создаём DataFrame (таблицу Pandas)
df = pd.DataFrame(data["events"])

# 5. Преобразуем столбец timestamp в формат даты и времени
df["timestamp"] = pd.to_datetime(df["timestamp"])

# 6. Считаем, сколько раз встречается каждый тип события
event_counts = df["signature"].value_counts()

# 7. Показываем результат в консоли
print("Количество событий по типам:")
print(event_counts)

# 8. Настраиваем размер графика
plt.figure(figsize=(14, 7))

# 9. Строим горизонтальную столбчатую диаграмму
event_counts.sort_values().plot(kind="barh")

# 10. Добавляем подписи и заголовок
plt.title("Распределение событий информационной безопасности по типам")
plt.xlabel("Количество событий")
plt.ylabel("Тип события")

# 11. Делаем подписи аккуратнее
plt.tight_layout()

# 12. Сохраняем график в файл
plt.savefig(project_folder / "event_distribution.png", dpi=300, bbox_inches="tight")

# 13. Показываем график на экране
plt.show()
