import vlc
from gpiozero import Button
import asyncio
from optical_utils import TrayStatus, detect_tray

btn_play_pause = Button(12, bounce_time=0.1)
btn_skip = Button(5, bounce_time=0.1)
btn_back = Button(6, bounce_time=0.1)
btn_eject = Button(13, bounce_time=0.1)

drive_status = detect_tray()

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
    last_status = TrayStatus.NO_DISK
    while True:
        drive_status = detect_tray()
        if last_status != TrayStatus.DISK_IN_TRY and drive_status == TrayStatus.DISK_IN_TRY:
            play_pause()

        await asyncio.sleep(1)
        last_status = drive_status

loop = asyncio.new_event_loop()
loop.create_task(drive_check())

print("Program started!")
loop.run_forever()
