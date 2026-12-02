# Проект FitLife - MVP версия 1.0
import sys

sys.stdout.reconfigure(encoding="utf-8")

WATER_PER_KG = 30
ML_TO_L = 1000
TOP_BORDER_WIDTH = 65
BOTTOM_BORDER_WIDTH = 47

# вывод приветствия
print(f" {'~' * TOP_BORDER_WIDTH}\n "
      f" Вас приветствует комманда FitLife, мы заботимся о вашем здоровье!\n "
      f" {'~' * TOP_BORDER_WIDTH}\n ")

# ввод имени и возраста
while True:
    user_name = input(" Введите имя: ")
    if user_name.strip():
        break
    print(" Ошибка: имя не может быть пустым.")

while True:
    age_text = input(" Возраст: ")
    try:
        user_age = int(age_text)
        if user_age > 0 and user_age < 150:  # разумный диапазон
            break
        print("Ошибка: возраст должен быть от 1 до 150.")
    except ValueError:
        print("Ошибка: введите целое число.")
# ввод веса и роста
while True:
    weight_text = input(" Укажите ваш вес (в кг): ")
    try:
        user_weight = float(weight_text)
        if user_weight > 0:
            break
        print(" Ошибка: вес должен быть больше нуля.")
    except ValueError:
        print(" Ошибка: введите число, например 70.5.")

while True:
    heigth_text = input(" Укажите ваш рост (в метрах, например 1.75): ")
    try:
        user_heigth = float(heigth_text)
        if user_heigth > 0:
            break
        print(" Ошибка: рост должен быть больше нуля.")
    except ValueError:
        print(" Ошибка: введите число, например 1.75.")

# расчет индекса массы тела
bmi = round(user_weight / user_heigth ** 2, 1)
# расчет рекомендуемой нормы воды
water_l = round(user_weight * WATER_PER_KG / ML_TO_L, 1)

# вывод отчета для пользователя
print(f"{'_' * BOTTOM_BORDER_WIDTH}\n\n"
      f" Отчет для пользователя: {user_name} ({user_age} г.)\n "
      f" Ваш Индекс Массы Тела: {bmi}\n "
      f" Рекомендуемая норма воды: {water_l} л.\n\n "
      f" Расчет окончен. Будьте здоровы! ")
