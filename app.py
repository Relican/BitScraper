from dash import Dash, dcc, html, Input, Output
import plotly.graph_objects as go
import pandas as pd
from datetime import date

app = Dash(__name__)

data = pd.read_excel("utils/BitCourse.xlsx")

app.layout = html.Div([
    html.H1('График изменения курса биткоина', style={'color': 'blue'}),
    html.H2("Выберите интервал дат:"),
    dcc.DatePickerRange(
        id='date-picker',
        min_date_allowed=date(2025, 9, 4),
        max_date_allowed=date(2025, 9, 18),
        initial_visible_month=date(2025, 9, 4),
        start_date=date(2025, 9, 4),
        end_date=date(2025, 9, 18),
        month_format='DD.MM.YYYY',
        display_format='DD.MM.YYYY'
    ),
    dcc.Graph(id="graph"),
])


@app.callback(
    Output("graph", "figure"),
    Input("date-picker", "start_date"),
    Input("date-picker", "end_date"))
def display_chart(start_date, end_date):
    df = data[data['datetime'].between(start_date, end_date)]
    df['median'] = df['value'].median()
    fig = go.Figure(
        data=go.Scatter(x=df["datetime"], y=df["value"], name="Значение Bitcoin"),
    )
    fig.add_trace(
        go.Scatter(x=df["datetime"], y=df["median"], line=dict(color='grey', dash='dot', ), name="Медианное значение"))
    fig.update_layout(autosize=True, height=600)
    fig.update_xaxes(type="date", tickformat="%d.%m.%Y")

    return fig


app.run(debug=True)
