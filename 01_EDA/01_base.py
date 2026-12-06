import pandas as pd

# Загрузить данные из файла music_eda_2348769.csv
data = pd.read_csv("../datasets/music_eda_500.csv")

# Осмотр данных
print(data.info())

artists = data['artist'].unique()
print(artists)

genres = data["genre"].unique()
print(f"Genres: {len(genres)}")

moods = data["mood"].unique()
print("mooded\n", moods)

shortest_song = data["duration_sec"].min()
print(f"Shortest song: {shortest_song}")

shortest_song_title = data.loc[data["duration_sec"] == shortest_song, ["title", "artist", "genre"]]
print(shortest_song_title)

longest_song = data["duration_sec"].max()
print(f"Longest song: {longest_song}")
longest_song_title = data.loc[data["duration_sec"] == longest_song, ["title", "artist", "genre"]]
print(longest_song_title)

genre_counts = data.value_counts('genre')
print(genre_counts)

avg_duration_by_genre = []

for genre in genres:
    avg_duration_for_current_genre = (data.loc[data["genre"] == genre, "duration_sec"]).mean()
    avg_duration_by_genre.append((genre, float(avg_duration_for_current_genre)))

print(avg_duration_by_genre)