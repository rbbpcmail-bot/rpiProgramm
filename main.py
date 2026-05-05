import logging
from logging.handlers import RotatingFileHandler
from datetime import datetime
import os
import sys
import time
import zero_hid
from zero_hid import keyboard


"""
add a way to stream the keyboard directly to a diff pc over hid but still being able to use it on this platform
 

"""

# Log file creation on system start up
log_file = "testlog.txt"                                #change later to real log file
handler = RotatingFileHandler(log_file, maxBytes=0, backupCount=10)  #maxBytes = 0 means there's no limit and the rollover will always happen if the system restarts but never if hits a byte limit

if os.path.exists(log_file):
    handler.doRollover()                                #creates new log file if "baselog.txt" already exists and adds a number after the .txt (.1 is always the newest)



def log_update(action):
    with open (log_file+".1", "a") as f:                #uses the newest Rollover file instead of the base log file
        action(f)                                       #(rollover always uses the base file plus the ending .1 as the newest file, on new rollover .1 becomes .2 and new .1 is created)



tAd = datetime.now().strftime("%d-%m-%Y %H:%M;%S")     #date + time for log files

#log_update(lambda f: f.write("  "))  that is the baseline on how to write to the log file
time.sleep(.3)
log_update(lambda f: f.write(f" - System Start up -\nCreated new log at: {tAd}\n\n"))
log_update(lambda f: f.write(f"System OS: {sys.platform}\n"))

#--------------------------------------------------------------------------------------













