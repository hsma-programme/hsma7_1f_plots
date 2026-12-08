import pandas as pd
import plotly.express as px

df = pd.DataFrame(
    {
        "time": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        "clinic_a": [3, 7, 2, 1, 4, 8, 1, 2, 3, 12],
        "clinic_b": [5, 4, 6, 3, 7, 5, 4, 6, 8, 9],
    }
)

df_long = df.melt(id_vars="time", var_name="clinic", value_name="patients")

fig = px.line(
    data_frame=df_long,
    x="time",
    y="patients",
    color="clinic",
    line_dash="clinic",
    title="Number of patients over time",
)

fig.update_layout(
    xaxis_title="Time",
    yaxis_title="Number of patients",
    legend_title="Clinic",
    height=400,
)

fig.show()
