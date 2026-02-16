import fcntl
import os
from enum import Enum

CDROM_DRIVE = '/dev/sr0'


class TrayStatus(Enum):
    NO_DISK = 1
    TRAY_OPEN = 2
    READING_TRAY = 3
    DISK_IN_TRY = 4


def detect_tray():
    """
    https://superuser.com/a/1367091

    detect_tray reads status of the CDROM_DRIVE.
    Statuses:
    1 = no disk in tray
    2 = tray open
    3 = reading tray
    4 = disk in tray
    """
    fd = os.open(CDROM_DRIVE, os.O_RDONLY | os.O_NONBLOCK)
    rv = fcntl.ioctl(fd, 0x5326)
    os.close(fd)
    return TrayStatus(rv)


def eject_disc():
    os.system("eject cdrom")
