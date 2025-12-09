def get_city_country(city, country, population=""):
    """Generate a formmated city country"""
    if population:
        city_country = city + "," + country + " - population " + str(population)
    else:
        city_country = city + "," + country
    return city_country.title()
