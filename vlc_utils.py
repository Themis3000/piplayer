import vlc

instance = vlc.Instance("--disc-caching=10000 --alsa-audio-device hw:1")
player = instance.media_player_new()
player.audio_set_volume(100)
list_player = instance.media_list_player_new()
list_player.set_media_player(player)

def start_disk_playback():
    tracks = instance.media_new("cdda:///dev/cdrom")
    media_list = instance.media_list_new()
    media_list.add_media(tracks)
    list_player.set_media_list(media_list)
    list_player.play()


def stop_disk_playback():
    list_player.stop()


def pause_play_playback():
    if player.get_state() == vlc.State.Playing:
        list_player.pause()
    else:
        list_player.play()

def skip_track():
    list_player.next()


def back_track():
    list_player.previous()
