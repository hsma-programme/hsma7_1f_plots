import pandas as pd
import plotly.express as px

df = pd.DataFrame(
    {
        "clinic": ["A", "B", "C", "D", "E"],
        "patients": [23, 17, 35, 8, 29],
    }
)

fig = px.bar(data_frame=df, x="clinic", y="patients", title="Attendance in clinics A-E")

fig.update_layout(
    xaxis_title="Clinic",
    yaxis_title="Number of patients",
    height=400,
)

fig.show()
