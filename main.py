import spotipy
from spotipy.oauth2 import SpotifyOAuth

# --- Authentication ---
# Put your credentials
SCOPE = "playlist-modify-public"

# --- Main Program ---
try:
   
    auth_manager = SpotifyOAuth(scope=SCOPE)
    
    sp = spotipy.Spotify(auth_manager=auth_manager)
    user_id = sp.current_user()["id"]

    # --- MENU ---
    print("\n--- Spotify Playlist Generator ---")
    print("1. By Year (Top 50 Hits)")
    print("2. By Artist (Similar Artist Radio)")
    print("3. By Genre (Genre Mix)")
    
    choice = input("Enter your choice (1, 2, or 3): ")

    # --- OPTION 1: BY YEAR ---
    if choice == '1':
        year = input("Enter a year (e.g., 2005): ")
        query = f"year:{year}"
        results = sp.search(q=query, type="track", limit=50)
        track_uris = [track["uri"] for track in results["tracks"]["items"]]
        playlist_name = f"Top 50 Hits of {year}"

    # --- OPTION 2: BY ARTIST ---
    elif choice == '2':
        artist_name = input("Enter an artist's name: ")
        results = sp.search(q=f"artist:{artist_name}", type="artist", limit=1)
        
        if not results['artists']['items']:
            print(f"Sorry, couldn't find an artist named {artist_name}.")
            track_uris = []
        else:
            artist_id = results['artists']['items'][0]['id'] 
            recs = sp.recommendations(seed_artists=[artist_id], limit=50) 
            track_uris = [track["uri"] for track in recs["tracks"]]
            playlist_name = f"Artist Radio: {artist_name}"

    # --- OPTION 3: BY GENRE ---
    elif choice == '3':
        genre = input("Enter a genre (e.g., funk, synthwave, jazz): ").lower()
        recs = sp.recommendations(seed_genres=[genre], limit=50)
        track_uris = [track["uri"] for track in recs["tracks"]]
        playlist_name = f"Genre Mix: {genre.title()}"

    else:
        print("Invalid choice. Please run the script again and enter 1, 2, or 3.")
        track_uris = []

    # --- PLAYLIST CREATION ---
    if track_uris:
        print(f"\nCreating playlist '{playlist_name}'...")
        playlist = sp.user_playlist_create(user=user_id, name=playlist_name, public=True)
        playlist_id = playlist["id"]
        sp.playlist_add_items(playlist_id, track_uris)
        
        print("\n✅ Success!")
        print(f"Your new playlist '{playlist_name}' has been created.")
        print(f"View it on Spotify: {playlist['external_urls']['spotify']}")

except Exception as e:
    print(f"\nAn error occurred: {e}")
    print("Please check your credentials and that the artist/genre you entered is valid.")