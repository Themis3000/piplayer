import vlc

instance = vlc.Instance()
player = instance.media_player_new()
player.audio_set_volume(30)
list_player = instance.media_list_player_new()
list_player.set_media_player(player)

def start_disk_playback():
    tracks = instance.media_new("cdda:///dev/cdrom")
    media_list = instance.media_list_new()
    media_list.add_media(tracks)
    list_player.set_media_list(media_list)
    # Should increase decoder buffer to 1000ms.
    tracks.add_option("--imem-pts-delay=1000")
    list_player.play()


def stop_disk_playback():
    player.stop()


def pause_play_playback():
    if player.get_state() == vlc.State.Playing:
        player.pause()
    else:
        player.play()
