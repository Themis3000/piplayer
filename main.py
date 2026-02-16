import vlc
from gpiozero import Button
from signal import pause
import asyncio
import optical_utils

btn_play_pause = Button(12, bounce_time=0.1)
btn_skip = Button(5, bounce_time=0.1)
btn_back = Button(6, bounce_time=0.1)
btn_eject = Button(13, bounce_time=0.1)

drive_status = optical_utils.TrayStatus.NO_DISK

# instance = vlc.Instance()
# player = instance.media_player_new()
# list_player = instance.media_list_player_new()
# list_player.set_media_player(player)


def play_pause():
    print("Play/pause pressed")

def skip():
    print("Skip pressed")

def back():
    print("Back pressed")

def eject():
    print("Eject pressed")

btn_play_pause.when_pressed = play_pause
btn_skip.when_pressed = skip
btn_back.when_pressed = back
btn_eject.when_pressed = eject

async def drive_check():
    global drive_status
    while True:
        drive_status = optical_utils.detect_tray()
        await asyncio.sleep(1)

loop = asyncio.new_event_loop()
loop.create_task(drive_check())

print("Program started!")
loop.run_forever()
