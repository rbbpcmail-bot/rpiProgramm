import logging
from logging.handlers import RotatingFileHandler
from datetime import datetime
import os
import sys
import time

log_file = "testlog.txt"
handler = RotatingFileHandler(log_file, maxBytes=0, backupCount=10)

start_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
log_filename = f"log_{start_time}.log"

logging.basicConfig(filename=log_filename, level=logging.INFO)
logging.info("System Start up\n created new log")


if os.path.exists(log_file):
    handler.doRollover()
"""try:
    print(x)
except Exception as e:              #prints the error message from the except output
    print("Error occured: ", e)



file = open("testlog.txt", "a")    #"a" instead of "w" for append mode (doesnt overwrite)


"""

try:                                      #this is how to write an error to the log file using try/except
    print(x)                              #e gets deleted so you have to store it in a variable for lambda to see it
except Exception as e:
    error = str(e)
    errorMsg = "Error occured: ", error
    log_update(lambda f: f.write(errorMsg)) #error on log_update cause the logging logic is only in main.py
