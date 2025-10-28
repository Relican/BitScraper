import pandas as pd
from datetime import date, datetime

data = pd.read_excel("utils/BitCourse.xlsx")

def avg_value(input_date: str):
    if date(2025, 9, 4) <= date(int(input_date.split(".")[2]), int(input_date.split(".")[1]), int(input_date.split(".")[0])) <= date(2025, 9, 18):
        df = data[data["datetime"].between(datetime(int(input_date.split(".")[2]), int(input_date.split(".")[1]), int(input_date.split(".")[0]), 0, 0 , 0),datetime(int(input_date.split(".")[2]), int(input_date.split(".")[1]), int(input_date.split(".")[0]), 23, 59 , 59))]
        avg = df["value"].mean().round(2)
        min = df["value"].min().round(2)
        max = df["value"].max().round(2)
        return f"Среднее значение за день: {avg}\nМинимальное значение: {min}\nМаксимальное значение: {max}"
    else:
        return f"Неверный формат даты"

