import requests
import pandas as pd

URL = "https://anapioficeandfire.com/api/characters?pageSize=50"

response = requests.get(URL)

if response.status_code == 200:

    characters = response.json()

    character_data = []

    for character in characters:

        name = character.get("name")

        if not name:
            name = "Unknown"

        tv_series = character.get("tvSeries", [])

        season_count = len([season for season in tv_series if season])

        character_data.append({
            "Character Name": name,
            "Number of Seasons": season_count
        })

    # Sort by appearances
    sorted_data = sorted(
        character_data,
        key=lambda x: x["Number of Seasons"],
        reverse=True
    )

    # Create DataFrame
    df = pd.DataFrame(sorted_data)

    # Export to Excel
    df.to_excel("characters.xlsx", index=False)

    print("Excel file created successfully")

else:
    print("Failed to fetch data")