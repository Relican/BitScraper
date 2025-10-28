import plotly.graph_objects as go
import pandas as pd
from datetime import date
import os

data = pd.read_excel("BitCourse.xlsx")
start_date = date(2025, 9, 4)
end_date = date(2025, 9, 18)

data['median'] = data['value'].median()
fig = go.Figure(
    data=go.Scatter(x=data["datetime"], y=data["value"], name="Значение Bitcoin"),
)
fig.add_trace(
    go.Scatter(x=data["datetime"], y=data["median"], line=dict(color='grey', dash='dot', ), name="Медианное значение"))
fig.update_layout(legend=dict(xanchor="left", yanchor="top"))
fig.update_xaxes(tickformat="%d.%m.%Y")
fig.write_image(os.path.join(os.path.dirname(os.getcwd()), "images","chart.jpg"), width=800, height=600)
