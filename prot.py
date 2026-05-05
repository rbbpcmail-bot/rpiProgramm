import os
import time
import sys
from sys import platform
import zero_hid
from zero_hid import keyboard
import pynput
from pynput.keyboard import Key, Controller

if os.path.exists('/dev/hidg0'):                                    #change for the usb bridge the pi has
    from zero_hid import Keyboard
else:                                                               #automatically changes the library depending on if your on working HID capable hardware or not
    from pynput.keyboard import Controller as Keyboard

kbd = Keyboard()

#kbd.type("")


#tested and works
def cmd_win_open():
    kbd.press(Key.cmd)
    kbd.press("r")
    kbd.release("r")
    kbd.release(Key.cmd)
    time.sleep(.1)
    kbd.type("cmd")
    kbd.press(Key.enter)
    kbd.release(Key.enter)


#not tested, probably works might need longer sleep time to work
def cmd_lin_open():
    kbd.press(Key.cmd)
    kbd.release(Key.cmd)
    kbd.type("cmd")
    time.sleep(.3)
    kbd.press(Key.enter)
    kbd.release(Key.enter)