# -*- coding: utf-8 -*-
from application.salary import calculate_salary
from application.db.people import get_employees
import datetime

def demo_standard_output():
    print("Внимание! Это важное сообщение! 🚨")

    # 2. Таблица
    print("\n" + "=" * 60)
    print("Сотрудники")
    print("=" * 60)
    print("{:<12} {:<20} {:<12}".format("Имя", "Должность", "Зарплата"))
    print("-" * 60)
    print("{:<12} {:<20} {:<12}".format("Анна", "Разработчик", "150000₽"))
    print("{:<12} {:<20} {:<12}".format("Борис", "Аналитик", "120000₽"))
    print("{:<12} {:<20} {:<12}".format("Светлана", "Менеджер", "130000₽"))
    print("=" * 60)

    # 3. Markdown
    print("\n## Отчёт за неделю")
    print("- Выполнено: 5 задач")
    print("- В работе: 3 задачи")
    print("- Задержки: 0")
    print("**Вывод:** неделя прошла продуктивно!")

    # 4. Статус выполнения (вместо прогресс‑бара)
    print("\nОбработка данных...")
    for i in range(3):
        print(f"Шаг {i + 1} завершён")

if __name__ == '__main__':
    calculate_salary()
    get_employees()
    demo_standard_output()

    current_time = datetime.datetime.now()
    print(f"\nТекущая дата и время: {current_time.strftime('%d.%m.%Y %H:%M:%S')}")