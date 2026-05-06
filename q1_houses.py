import requests

URL = "https://anapioficeandfire.com/api/houses?pageSize=50"

response = requests.get(URL)

if response.status_code == 200:
    houses = response.json()

    house_list = []

    for house in houses:
        name = house.get("name", "Unknown House")
        region = house.get("region", "Unknown Region")

        house_list.append((name, region))

    # Sort alphabetically
    house_list.sort(key=lambda x: x[0])

    # Write into text file
    with open("houses_regions.txt", "w", encoding="utf-8") as file:
        for name, region in house_list:
            file.write(f"House: {name} | Region: {region}\n")

    print("Data successfully written to houses_regions.txt")

else:
    print("Failed to fetch data")