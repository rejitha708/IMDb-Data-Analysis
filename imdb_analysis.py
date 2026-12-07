#TASK - 1

#Question - 1

import pandas as pd
movies = pd.read_csv("imdb_data.csv")

#Question - 2

print(movies.shape)

#Question - 3

print(movies.info())

#Question - 4

print(movies.describe())

#TASK - 2

#Question - 1

print(movies.columns.tolist())
movies['Gross'] = movies['Gross'] / 1000000
movies['budget'] = movies['budget'] / 1000000
print(movies[['Gross','budget']].head())

#Question - 2

movies['profit'] = movies['Gross'] - movies['budget']
print(movies[['Title', 'Gross', 'budget', 'profit']].head())

#Question - 3

movies = movies.sort_values(by='profit', ascending=False)
print(movies[['Title', 'profit']])

#Question - 4

Top10 = movies.iloc[0:10]
print(Top10)

#Question - 5

Negative_profit = movies[movies['profit'] < 0]

print(Negative_profit[['Title', 'Gross', 'budget', 'profit']])

#Question - 6

movies['MetaCritic'] = movies['MetaCritic'] / 10
print(movies[['Title', 'MetaCritic']].head())

#Question - 7

movies['average_rating'] = (movies['IMDb_rating'] + movies['MetaCritic']) / 2
print(movies[['Title', 'IMDb_rating', 'MetaCritic', 'average_rating']].head())

#Question - 8

movies = movies.sort_values(by='average_rating', ascending=False)
print(movies[['Title', 'IMDb_rating', 'MetaCritic', 'average_rating']])

#Question - 9

result = movies[
    (movies['MetaCritic'] < 0.5) &
    (movies['average_rating'] > 8)
]
print(result[['Title', 'MetaCritic', 'average_rating']])

#Question - 10

movies['total_likes'] = (
    movies['actor_1_facebook_likes'] +
    movies['actor_2_facebook_likes'] +
    movies['actor_3_facebook_likes']
)
movies = movies.sort_values(by='total_likes', ascending=False)
Top5 = movies.iloc[0:5]
print(Top5[['actor_1_name', 'actor_2_name', 'actor_3_name', 'total_likes']])
trios = Top5[['actor_1_name', 'actor_2_name', 'actor_3_name']].values.tolist()
print(trios)

#Question - 11

movies = movies.sort_values(by='CVotesU18', ascending=False)
PopularR = movies.iloc[0:10]
print(PopularR[['Title', 'CVotesU18']])
