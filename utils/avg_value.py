import pandas as pd
from datetime import date, datetime

data = pd.read_excel("utils/BitCourse.xlsx")

def avg_value(input_date: str):
    df = data[data["datetime"].between(datetime(int(input_date.split(".")[2]), int(input_date.split(".")[1]), int(input_date.split(".")[0]), 0, 0 , 0),datetime(int(input_date.split(".")[2]), int(input_date.split(".")[1]), int(input_date.split(".")[0]), 23, 59 , 59))]
    avg = df["value"].mean().round(2)
    min = df["value"].min().round(2)
    max = df["value"].max().round(2)
    return f"Среднее значение за день: {avg}\nМинимальное значение: {min}\nМаксимальное значение: {max}"


avg_value("04.09.2025")
