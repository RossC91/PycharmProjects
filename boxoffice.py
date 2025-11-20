import pandas as pd
import requests

API_KEY = '37ae2da4'  # My OMDb API key
CSV_FILE = 'movies.csv'        # Your input CSV

# Load movie titles from CSV
df = pd.read_csv(CSV_FILE)

def get_box_office(title):
    url = f'http://www.omdbapi.com/?t={title}&apikey={API_KEY}'
    res = requests.get(url).json()
    # print(res)
    if res['Response'] == 'True' and 'BoxOffice' in res:
        box_office = res.get('BoxOffice', 'N/A')
        year = res.get('Year', 'N/A')
        return pd.Series([box_office, year])
    else:
        return pd.Series(['N/A', 'N/A'])


# Apply to each row
df[['box_office','Year']] = df['title'].apply(get_box_office)
# Convert year to numeric
df['Year'] = pd.to_numeric(df['Year'], errors='coerce')

# Keep most recent movie per title
# df_latest = df.sort_values('Year', ascending=False).drop_duplicates(subset='title', keep='first')

# Sort by box office (optional: clean $ strings for sorting)
# df_latest['box_office_clean'] = df_latest['box_office'].str.replace('[$,]', '', regex=True).astype(float)
# df_sorted = df_latest.sort_values(by='box_office_clean', ascending=False)

# Display
print("--------USA domastic only--------")
print(df[['title', 'Year', 'box_office']])