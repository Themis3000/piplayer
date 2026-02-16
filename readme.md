# PiPlayer
I'm working on making my own ideal cd player. I decided to use an old raspberry pi (2 model b) I had lying around for it.

This is the script I run on the pi to make it work. It:

- Starts playback when a disc is inserted
- Treats GPIO pin 12 as a pause/play button
- Treats GPIO pin 5 as a skip track button
- Treats GPIO pin 6 as a previous track button
- Treats GPIO pin 13 as a disc eject button
- Relies on VLC being installed on the system for playback

And that's pretty much it. I'll update with more details about the build once the project is complete.