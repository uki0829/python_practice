import plotly.express as px
from die import Die

die_1 = Die(8)
die_2 = Die(8)

results = [die_1.roll() * die_2.roll() for _ in range(1000)]

frequencies = []
max_result = die_1.num_sides * die_2.num_sides
poss_results = range(2, max_result + 1)
for value in poss_results:
    frequency = results.count(value)
    frequencies.append(frequency)

title = "Result for D8 and D8 product 1000 Times"
labels = {"x": "Results", "y": "Frequency"}
fig = px.bar(x=poss_results, y=frequencies, title=title, labels=labels)
fig.update_layout(xaxis_dtick=1)
fig.show()
