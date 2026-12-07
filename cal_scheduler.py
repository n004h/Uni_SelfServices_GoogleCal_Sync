import subprocess
import schedule
from datetime import datetime
import logging
import keyboard
import asyncio

#from cal_main import mainNew as calenderUpdater
from cal_main import mainNew

logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.FileHandler("debug.log"),
        logging.StreamHandler()
    ]
)
#c_handler = logging.StreamHandler()
#c_handler.setLevel(logging.INFO)
#c_format = logging.Formatter('%(name)s - %(levelname)s - %(message)s')
#c_handler.setFormatter(c_format)
#logger.addHandler(c_handler)
#logger.setLevel(logging.DEBUG) #WHYYYYYYY???????????????????????
#logging.basicConfig()

schedule_logger = logging.getLogger('schedule')
schedule_logger.setLevel(level=logging.INFO)

def updateCalender():
    result = asyncio.run(mainNew())

INTERVAL = 30

logger.info(f'Scheduler started, Interval[min]: {INTERVAL}')
schedule.every(INTERVAL).minutes.do(updateCalender)
print('Press x to exit')
while True:
    if keyboard.is_pressed('x'): exit()
    schedule.run_pending()