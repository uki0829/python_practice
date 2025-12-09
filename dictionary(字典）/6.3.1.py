user_0 = {
    "username": "uki0829",
    "firstname": "hefeng",
    "lastname": "zhang",
}
for (
    key,
    value,
) in (
    user_0.items()
):  # when using for loop to extract from dict, you have to specify the key and value variable in the loop
    print(f"{key.title()}:{value}\n")
