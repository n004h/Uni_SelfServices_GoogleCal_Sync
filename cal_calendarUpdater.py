import asyncio
from datetime import datetime
from cal_main import mainNew
import logging
import time
import json
#import _pickle as cPickle
import pickle

from cal_googleCalendar_reqs import getCalendarEventsAsync
from cal_googleCalendar_reqs import addEventToCalendar
from cal_googleCalendar_reqs import deleteEvent
from cal_selfServices_reqs import getSelfServicesEventsAsync

DEBUG = 0

class CalendarUpdater:
    name = str
    #startDateTime = datetime
    #endDateTime = datetime
    googleCalendarCredentialFilePath = str
    googleCalendarID = str
    selfServiceUserID = str
    selfServiceUserHash = str

    def __init__(self):
        self.x = 1

    def __logic():
        pass

    def run():
        result = asyncio.run(mainNew())

    @classmethod
    def save(self):
        print(vars(self))
        #file = open(self.name+'.txt','w')
        with open(f'test.txt', 'wb') as file:
            file.write(vars(self))
        #file.close()