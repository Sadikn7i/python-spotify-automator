# Spotify Playlist Generator

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)

An interactive command-line tool that connects to the Spotify Web API to automatically generate custom playlists in your account. Create playlists based on a specific year's top hits, an "artist radio" of similar musicians, or a curated mix from a chosen genre.

--- Spotify Playlist Generator ---
How do you want to create a playlist?
1. By Year (Top 50 Hits)
2. By Artist (Similar Artist Radio)
3. By Genre (Genre Mix)
Enter your choice (1, 2, or 3): 2
Enter an artist's name: Daft Punk

Creating playlist 'Artist Radio: Daft Punk'...

✅ Success!
Your new playlist 'Artist Radio: Daft Punk' has been created.
View it on Spotify: https://open.spotify.com/playlist/...


## 🚀 Key Features

* **Interactive Menu:** A user-friendly command-line interface to choose your desired playlist type.
* **Three Generation Modes:**
    * **By Year:** Creates a playlist of the top 50 most popular songs from any given year.
    * **By Artist:** Generates an "artist radio" playlist with 50 tracks from a chosen artist and other similar musicians.
    * **By Genre:** Curates a 50-song playlist based on one of Spotify's many available genres.
* **Direct Playlist Creation:** Automatically creates the new playlist and adds the songs directly to your personal Spotify account.
* **Secure Credential Handling:** Uses a `.env` file to safely manage your Spotify API keys, keeping them separate from the main source code.
* **Simple Authentication:** Utilizes the Spotipy library to handle the OAuth 2.0 authentication flow with Spotify.

## 🛠️ Tech Stack

* **Core Library:** [Spotipy](https://spotipy.readthedocs.io/)
* **API:** [Spotify Web API](https://developer.spotify.com/documentation/web-api)
* **Language:** Python

## ⚙️ Getting Started

Follow these steps to get the project running on your local machine.

### Prerequisites

* Python 3.9+
* A Spotify account (Free or Premium is fine).

### Installation & Running

1.  **Clone the repository:**
    ```sh
    git clone [https://github.com/YOUR_USERNAME/spotify-playlist-generator.git](https://github.com/YOUR_USERNAME/spotify-playlist-generator.git)
    ```

2.  **Navigate to the project directory:**
    ```sh
    cd spotify-playlist-generator
    ```

3.  **Install dependencies:**
    This project depends on the `spotipy` library. Install it using pip (it's recommended to have a `requirements.txt` file with `spotipy` listed inside).
    ```sh
    pip install spotipy
    ```

4.  **Set Up Credentials:**
    * Go to the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard/) and "Create an App" to get your credentials.
    * In your app's settings, add `http://127.0.0.1:8888` as a Redirect URI.
    * In your project folder, create a new file named `.env`.
    * Add your credentials to the `.env` file like this, replacing the placeholders with your actual keys:
        ```
        SPOTIPY_CLIENT_ID='YOUR_CLIENT_ID_HERE'
        SPOTIPY_CLIENT_SECRET='YOUR_CLIENT_SECRET_HERE'
        SPOTIPY_REDIRECT_URI='[http://127.0.0.1:8888](http://127.0.0.1:8888)'
        ```

## How to Use

* **Run the script:** Open your terminal in the project directory and run the command:
    ```sh
    python main.py
    ```
* **First-Time Authorization:** The first time you run it, a browser window will open. Log in to Spotify and agree to grant permissions. You will be redirected to a page at `127.0.0.1`. Copy the full URL of this page and paste it back into your terminal when prompted.
* **Use the Menu:** Once authorized, the menu will appear. Enter a number (`1`, `2`, or `3`) to make your choice.
* **Provide Input:** Enter the year, artist name, or genre when prompted.
* **Enjoy Your Playlist:** The script will create the playlist and print a link for you to open it directly in Spotify.

## Customization

It's easy to customize the script's behavior in `main.py`:

* **Playlist Size:** Change the `limit=50` parameter in the `sp.search()` or `sp.recommendations()` calls to generate longer or shorter playlists.
* **New Features:** Add a new `elif choice == '4':` block to the menu to create your own playlist generation logic (for example, based on a single seed track).

## 📄 License

This project is distributed under the MIT License.
