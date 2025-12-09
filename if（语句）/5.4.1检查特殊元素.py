requested_topppings = ["mushrooms", "extra cheese", "green peppers"]
for requested_topping in requested_topppings:
    if (
        requested_topping == "green peppers"
    ):  # when the topping is green peppers we use if statement to skip it
        print("Sorry, we are out of green peppers right now.")
    else:
        print("Adding " + requested_topping + ".")
print("\nFinished making your pizza!")
