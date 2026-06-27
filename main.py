from gpiozero import Button
import asyncio
import optical_utils
from optical_utils import TrayStatus
import vlc_utils

btn_play_pause = Button(6, bounce_time=0.1)
btn_skip = Button(13, bounce_time=0.1)
btn_back = Button(5, bounce_time=0.1)
btn_eject = Button(12, bounce_time=0.1)

drive_status = optical_utils.detect_tray()


def play_pause():
    print("Play/pause pressed")
    vlc_utils.pause_play_playback()

def skip():
    print("Skip pressed")
    vlc_utils.skip_track()

def back():
    print("Back pressed")
    vlc_utils.back_track()

def eject():
    print("Eject pressed")
    vlc_utils.stop_disk_playback()
    optical_utils.eject_disc()

btn_play_pause.when_pressed = play_pause
btn_skip.when_pressed = skip
btn_back.when_pressed = back
btn_eject.when_pressed = eject

async def drive_check():
    global drive_status
    if drive_status == TrayStatus.DISK_IN_TRY:
        vlc_utils.start_disk_playback()
    last_status = drive_status
    while True:
        drive_status = optical_utils.detect_tray()
        if last_status != TrayStatus.DISK_IN_TRY and drive_status == TrayStatus.DISK_IN_TRY:
            print("starting playback!")
            vlc_utils.start_disk_playback()
        elif last_status == (TrayStatus.DISK_IN_TRY or TrayStatus.READING_TRAY) and \
             drive_status == (TrayStatus.TRAY_OPEN or TrayStatus.NO_DISK):
            vlc_utils.stop_disk_playback()

        await asyncio.sleep(1)
        last_status = drive_status

loop = asyncio.new_event_loop()
loop.create_task(drive_check())

print("Program started!")
loop.run_forever()
