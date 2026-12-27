import random

playlists = {
    "calm": ["Jhol - Acoustic", "Arz Kiya Hai", "Samjho Na", "Ishq"],
    "romantic": ["Jo Tum Mere Ho", "Heeriye", "Tum Hi Ho", "Agar Tum Saath Ho"],
    "energetic": ["Softly", "Tauba Tauba", "Brown Rang", "Bitch I'm Back"],
    "study": ["Iktara", "Kesariya", "Hawayein", "Qaafirana"],
    "gaming": ["52 Bars", "Cheques", "Born to Shine", "GOAT"],
}


def show_playlist(mood):
    songs = playlists[mood][:]  # copy the list so shuffling doesn't change the original
    random.shuffle(songs)
    print(f"\nYour {mood} playlist (shuffled):")
    for i, song in enumerate(songs, start=1):
        print(f"{i}. {song}")


print("Welcome to Playlist Mood Generator!")
print("Moods: calm, romantic, energetic, study, gaming")
print("Type 'quit' to exit.")

while True:
    mood = input("\nYour mood: ").lower().strip()
    if mood == "quit":
        print("Goodbye! Happy listening.")
        break
    if mood in playlists:
        show_playlist(mood)
    else:
        print("Sorry, I don't have that mood yet.")
