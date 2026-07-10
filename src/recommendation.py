import os
from sklearn.metrics.pairwise import cosine_similarity


def recommend_songs(df, song_name):
    """
    Recommend songs similar to the given song.
    """

    song_name = song_name.strip().lower()

    df["track_name_lower"] = df["track_name"].str.lower()

    if song_name not in df["track_name_lower"].values:
        print("\n❌ Song not found!")
        return

    numeric_features = [
        "danceability",
        "energy",
        "loudness",
        "speechiness",
        "acousticness",
        "instrumentalness",
        "liveness",
        "valence",
        "tempo"
    ]

    similarity = cosine_similarity(df[numeric_features])

    index = df[df["track_name_lower"] == song_name].index[0]

    scores = list(enumerate(similarity[index]))

    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    print("\n🎵 Recommended Songs:\n")

    count = 0
    recommended = {song_name}

    for i in scores[1:]:

        row = df.iloc[i[0]]

        if row["track_name"] in recommended:
            continue

        recommended.add(row["track_name"])

        row = df.iloc[i[0]]

        print(f"🎵 Song   : {row['track_name']}")
        print(f"👤 Artist : {row['track_artist']}")
        print(f"🎼 Genre  : {row['playlist_genre']}")
        print("-" * 40)

        count += 1

        if count == 5:
            break