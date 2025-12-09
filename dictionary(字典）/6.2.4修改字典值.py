alien_0 = {"color": "green"}
print("The alien's color is " + alien_0["color"] + ".")
alien_0["color"] = "yellow"
print("The alien's color is " + alien_0["color"] + ".")

alien_0 = {"x_position": 0, "y_position": 25, "speed": "medium"}
print("Original x-position:" + str(alien_0["x_position"]))
alien_0["speed"] = "fast"
# 向右移动外星人
# 根据速度来移动外星人的距离
if alien_0["speed"] == "slow":
    x_increment = 1
elif alien_0["speed"] == "medium":
    x_increment = 2
else:
    x_increment = 3

# 新位置等于老位置加上增量￼
alien_0["x_position"] = alien_0["x_position"] + x_increment
print("New x-position:" + str(alien_0["x_position"]))
