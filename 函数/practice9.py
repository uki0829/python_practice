def car_profile(manufacturer, model, **car_info):
    car_info["manufacturer"] = manufacturer.title()
    car_info["model"] = model.title()
    return print(car_info)
