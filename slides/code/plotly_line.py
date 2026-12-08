import plotly.express as px

time = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
patients = [3, 7, 2, 1, 4, 8, 1, 2, 3, 12]

fig = px.line(
    x=time,
    y=patients,
    title="Number of patients over time",
)

fig.update_layout(
    xaxis_title="Time",
    yaxis_title="Number of patients",
    height=400,
)

fig.show()
