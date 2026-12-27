playlists = {
    "calm": ["Jhol - Acoustic", "Arz Kiya Hai", "Samjho Na", "Ishq"],
    "romantic": ["Jo Tum Mere Ho", "Heeriye", "Tum Hi Ho", "Agar Tum Saath Ho"],
    "energetic": ["Softly", "Tauba Tauba", "Brown Rang", "Bitch I'm Back"],
}

print("How are you feeling? calm / romantic / energetic")
mood = input("Your mood: ").lower().strip()

songs = playlists.get(mood)

if songs:
    print(f"\nYour {mood} playlist:")
    for i, song in enumerate(songs, start=1):
        print(f"{i}. {song}")
else:
    print("Sorry, I don't have that mood yet.")
