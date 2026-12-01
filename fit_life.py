# Проект FitLife - MVP версия 1.0
import sys

sys.stdout.reconfigure(encoding="utf-8")

WATER_PER_KG = 30
ML_TO_L = 1000
HELLO_PRINT = 65
BUY_PRINT = 47

# вывод приветствия
print(f" {'~' * HELLO_PRINT}\n "
      f" Вас приветствует комманда FitLife, мы заботимся о вашем здоровье!\n "
      f" {'~' * HELLO_PRINT}\n ")

# ввод имени и возраста
user_name = input(" Введите имя: ")
user_age = int(input(" Возраст: "))
# ввод веса и роста
user_weight = float(input(" Укажите ваш вес (в кг): "))
user_heigth = float(input(" Укажите ваш рост (в метрах, например 1.75): "))
# расчет индекса массы тела
bmi = user_weight / (user_heigth ** 2)
bmi = round(bmi, 1)
# расчет рекомендуемой нормы воды
water_ml = user_weight * WATER_PER_KG
water_l = water_ml / ML_TO_L
water_l = round(water_l, 1)
# вывод отчета для пользователя
print(f"{'_' * BUY_PRINT}\n\n"
      f" Отчет для пользователя: {user_name} ({user_age} г.)\n "
      f" Ваш Индекс Массы Тела: {bmi}\n "
      f" Рекомендуемая норма воды: {water_l} л.\n\n "
      f" Расчет окончен. Будьте здоровы! ")
