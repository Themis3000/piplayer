from gpiozero import Button
from signal import pause

btn_play_pause = Button(12, bounce_time=0.1)
btn_skip = Button(5, bounce_time=0.1)
btn_back = Button(6, bounce_time=0.1)
btn_eject = Button(13, bounce_time=0.1)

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

print("listening for button presses...")

pause()
