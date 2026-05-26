import pandas as pd

df = pd.read_csv('imdb_top_1000.csv')

print("Shape:", df.shape)
print(df.isnull().sum())

df = df.drop_duplicates()
df = df.dropna(subset=['IMDB_Rating', 'No_of_Votes'])

df['Gross'] = df['Gross'].str.replace(',', '')
df['Gross'] = pd.to_numeric(df['Gross'], errors='coerce')
df['Gross'] = df['Gross'].fillna(df['Gross'].mean())

df['Released_Year'] = pd.to_numeric(df['Released_Year'], errors='coerce')
df['No_of_Votes'] = df['No_of_Votes'].astype(str).str.replace(',', '').astype(int)

df = df.rename(columns={
    'Series_Title': 'Movie_Name',
    'Released_Year': 'Year',
    'IMDB_Rating': 'Rating',
    'No_of_Votes': 'Votes'
})

print("After Cleaning Shape:", df.shape)
print(df.isnull().sum())

df.to_csv('imdb_clean.csv', index=False)
print("Done! imdb_clean.csv saved!")