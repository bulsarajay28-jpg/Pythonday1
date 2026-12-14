class MusicPlayer:
    def play(self):
        print("Playing music from the default music player.")

class Spotify(MusicPlayer):
    def play(self):
        print("Playing music from Spotify.")

music_player = MusicPlayer()
spotify_player = Spotify()
music_player.play()
spotify_player.play()