from flask import Flask
from datetime import datetime

app = Flask(__name__)

storage = {}


@app.route('/add/<date>/<int:number>')
def add_num(date: str, number: int):
    """
        Добавляет ежедневную трату в систему.

        Args:
            date (str): Дата в формате YYYYMMDD
            number (int): Сумма траты в рублях

        Returns:
            str: Сообщение о успешном добавлении или ошибке

        Raises:
            ValueError: Если формат даты некорректен
    """
    try:
        datetime.strptime(date, "%Y%m%d")
    except ValueError:
        return ValueError("Неверный формат даты. Используйте YYYYMMDD.")

    year = int(date[:4])
    month = int(date[4:6])
    day = int(date[6:8])

    storage.setdefault(year, {}).setdefault(month, {}).setdefault(day, 0)
    storage[year][month][day] += number

    storage[year].setdefault('total', 0)
    storage[year]['total'] += number

    storage[year][month].setdefault('total', 0)
    storage[year][month]['total'] += number

    return f'Трата за {day}.{month}.{year} успешно добавлена: {number} руб.'


@app.route('/calculate/<int:year>')
def calculate_year(year: int):
    """
        Возвращает суммарные траты за указанный год.

        Args:
            year (int): Год для расчета трат

        Returns:
            str: Сообщение с суммарной тратой за год или об отсутствии данных
    """
    if year not in storage:
        return f'Нет данных за {year} год.'

    total = storage[year].get('total', 0)
    return f'Суммарная трата за {year} год: {total} руб.'


@app.route('/calculate/<int:year>/<int:month>')
def calculate_month(year: int, month: int):
    """
        Возвращает суммарные траты за указанный месяц и год.

        Args:
            year (int): Год для расчета трат
            month (int): Месяц для расчета трат (1-12)

        Returns:
            str: Сообщение с суммарной тратой за месяц или об отсутствии данных
    """
    if year not in storage or month not in storage[year]:
        return f'Нет данных за {month}.{year}.'

    total = storage[year][month].get('total', 0)
    return f'Суммарная трата за {month}.{year}: {total} руб.'


if __name__ == '__main__':
    app.run(debug=True)