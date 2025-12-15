import pandas as pd

df = pd.read_csv("geoip.csv")


df["network"] = df["network"].astype(str).str.strip()

mask_network = df["network"].str.startswith("91.226")
mask_asia = df["continent_name"] == "Asia"



filtered = df.loc[mask_network & mask_asia, ["network", "country_name"]]

# 3. Kirjoita tulos uuteen csv-tiedostoon
filtered.to_csv("Karhu_Joonatan_Filtered_ips.csv", index=False)

