def describe_city(city, country="China"):
    return print(f"{city.title()} is in {country.title()}.")


describe_city("beijing")
describe_city("shanghai")
describe_city("tokyo", "japan")
