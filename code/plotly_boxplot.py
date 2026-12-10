import pandas as pd
import plotly.express as px

clinic_a = [9, 9, 13, 4, 9, 7, 4, 4, 7, 3, 7, 16, 6, 8, 6, 2, 24, 11, 1, 7,
            4, 3, 7, 4, 12, 3, 4, 3, 7, 5, 8, 2, 5, 11, 8, 5, 11, 12, 2, 5]
clinic_b = [11, 5, 6, 13, 12, 8, 10, 11, 11, 13, 11, 10, 9, 13, 3, 10, 10, 6, 11, 8,
            13, 10, 12, 14, 11, 7, 5, 15, 10, 8, 10, 9, 13, 10, 10, 8, 11, 7, 12, 15]

df_a = pd.DataFrame({"clinic": "Clinic A", "waiting_time": clinic_a})
df_b = pd.DataFrame({"clinic": "Clinic B", "waiting_time": clinic_b})
df = pd.concat([df_a, df_b])

fig = px.box(
    data_frame=df,
    x="clinic",
    y="waiting_time",
    title="Waiting times by clinic",
)

fig.update_layout(
    xaxis_title="Clinic",
    yaxis_title="Waiting time (minutes)",
    height=400,
)

fig.show()