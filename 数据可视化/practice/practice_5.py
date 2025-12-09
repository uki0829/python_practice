from random_walk import RandomWalk
import plotly.express as px

rw = RandomWalk(5000)
rw.fill_walk()
step = list(range(len(rw.x_values)))
fig = px.scatter(
    x=rw.x_values,
    y=rw.y_values,
    title="Random Walk Visualization (Plotly)",
    labels={"x": "X Position", "y": "Y Position"},
    color=step,
    color_continuous_scale="Viridis",
)
# fig.add_scatter(x=[0],y=[0],mode="markers",marker=dict(color="red", size=20))
fig.show()
