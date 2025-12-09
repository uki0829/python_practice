import matplotlib.pyplot as plt

alien_0 = {"color": "green", "points": 18}
alien_1 = {"color": "blue", "points": 20}
alien_2 = {"color": "red", "points": 30}
aliens = [alien_0, alien_1, alien_2]

for alien in aliens:
    print(alien)

aliens = []

for alien_num in range(30):
    new_alien = {
        "color": "green",
        "points": 18,
    }
    aliens.append(new_alien)

for alien in aliens[:5]:
    print(alien)

print(str(len(aliens)))

aliens = []

for alien_num in range(0, 30):
    new_alien = {"color": "green", "points": 18, "speed": "slow"}
    aliens.append(new_alien)
for alien in aliens[0:3]:
    if alien["color"] == "green":
        alien["color"] = "yellow"
        alien["speed"] = "fast"
        alien["points"] = "50"
for alien in aliens[0:5]:
    print(alien)
# x = [0.2, 0.4, 0.6, 0.8, 1.0]
# y = [1, 2, 3, 4, 5]
# plt.scatter(x, y, c ='r', marker='x')
# plt.title("Simple Scatter Plot")
# plt.xlabel("X Axis")
# plt.ylabel("Y Axis")
# plt.show()
