import requests
import pandas as pd


WORLD_BANK_PPP_URL = (
    "https://api.worldbank.org/v2/country/all/"
    "indicator/PA.NUS.PPP?format=json&date=2024&per_page=300"
)

EXCHANGE_RATE_API = "https://v6.exchangerate-api.com/v6/6240b61c6b874b3519ff3a12/latest/USD"

response = requests.get(WORLD_BANK_PPP_URL)
data = response.json()
records = data[1]

# print(records)
# df = pd.DataFrame(records)
# df.to_csv("PPP values.csv")
# print(df.iloc[0,:])

def load_country_currency_map(path="symbols.csv"):
    df = pd.read_csv(
        filepath_or_buffer=path,
        sep="\t",
        encoding="utf-8"
    )

    return df.head().loc[:,["Country", "Code ISO 4217", "Symbol"]]

print(load_country_currency_map())


