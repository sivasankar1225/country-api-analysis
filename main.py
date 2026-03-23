import requests
import pandas as pd

url = "https://restcountries.com/v3.1/all?fields=name,population,region,area"

try:
    response = requests.get(url)

    print("Status Code:", response.status_code)

    if response.status_code == 200:
        data = response.json()
        print("Total countries:", len(data))
    else:
        print("Failed to fetch data")

except Exception as e:
    print("Error:", e)

countries_list = []

for country in data:
    name = country.get("name", {}).get("common", "N/A")
    population = country.get("population", 0)
    region = country.get("region", "N/A")
    area = country.get("area", 0)

    countries_list.append({
        "Name": name,
        "Population": population,
        "Region": region,
        "Area": area
    })
    import pandas as pd

df = pd.DataFrame(countries_list)

print(df.head(10))
# Region with highest total population
region_population = df.groupby("Region")["Population"].sum()
max_region = region_population.idxmax()

print("\nRegion with highest population:", max_region)


# Country with largest area
max_area_country = df.loc[df["Area"].idxmax()]

print("Country with largest area:", max_area_country["Name"])