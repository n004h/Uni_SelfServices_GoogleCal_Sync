import logging
import asyncio
import time
import os

from cal_googleCalendar_reqs import getCalendarEventsAsync
from cal_googleCalendar_reqs import addEventToCalendarAsync
from cal_googleCalendar_reqs import deleteEventAsync
from cal_selfServices_reqs import getSelfServicesEventsAsync

from config import (
    DEBUG,
    SELFSERVICE_USER_ID,
    SELFSERVICE_HASH,
    GOOGLE_CALENDAR_ID,
    GOOGLE_CREDENTIALS_FILE
)

logger = logging.getLogger(__name__)


async def mainNew():
    logger.info('Calender-Update started')
    selfservice_events_dict, calendar_events_dict = await asyncio.gather(
        getSelfServicesEventsAsyncSELFSERVICE_USER_ID, SELFSERVICE_HASH), 
        getCalendarEventsAsync(GOOGLE_CREDENTIALS_FILE, GOOGLE_CALENDAR_ID)
    )

    #selfservice_events_dict = getSelfServicesEventsNew()
    if len(selfservice_events_dict) < 5: 
        logger.critical('To few SelfServices Events')
        return

    #calendar_events_dict = getCalendarEventsNew()
    if len(calendar_events_dict) < 1: 
        logger.critical('To few Calendar Events')
        #return

    nOfEventsAdded = 0
    coroutineAdd = []
    #coroutines= []
    for selfservice_event_key, (endDateTime, description) in selfservice_events_dict.items():
        startDateTime, titel = selfservice_event_key
        if selfservice_event_key in calendar_events_dict:
            logger.debug(f'Event on selfservices and in calendar. No Action taken: {startDateTime} {endDateTime} {titel} {description}')
            del calendar_events_dict[selfservice_event_key]
        else:          
            logger.warning(f'Event on selfservice but NOT in calendar. Added to Calendar: {startDateTime} {endDateTime} {titel} {description}')
            coroutineAdd.append(addEventToCalendarAsync(GOOGLE_CREDENTIALS_FILE, GOOGLE_CALENDAR_ID, titel, description, startDateTime, endDateTime))
            #asyncio.create_task(addEventToCalendarAsync(GOOGLE_CREDENTIALS_FILE, GOOGLE_CALENDAR_ID, titel, description, startDateTime, endDateTime))
            await addEventToCalendarAsync(GOOGLE_CREDENTIALS_FILE, GOOGLE_CALENDAR_ID, titel, description, startDateTime, endDateTime)
            time.sleep(0.5)
            nOfEventsAdded += 1

    #if not DEBUG: await asyncio.gather(*coroutineAdd)

    coroutineDelete = []
    for remaining_event_key, (endDateTime, description, eventID) in calendar_events_dict.items():
        startDateTime, titel = remaining_event_key
        logger.warning(f'Event NOT on selfservice but in calendar. Removed from Calendar: {startDateTime} {endDateTime} {titel} {description} {eventID}')      
        #asyncio.create_task(deleteEventAsync(GOOGLE_CREDENTIALS_FILE, GOOGLE_CALENDAR_ID, eventID))
        coroutineDelete.append(deleteEventAsync(GOOGLE_CREDENTIALS_FILE, GOOGLE_CALENDAR_ID, eventID))
        await deleteEventAsync(GOOGLE_CREDENTIALS_FILE, GOOGLE_CALENDAR_ID, eventID)
        time.sleep(0.5)

    #if not DEBUG: await asyncio.gather(*coroutineDelete)
    #for coroutine in coroutines:
    #    asyncio.run(coroutine)
    #    time.sleep(1)

    result = {'SelfServicesEvents_checked': len(selfservice_events_dict), 
              'CalendarEvents_deleted': len(calendar_events_dict), 
              'CalendarEvents_added': nOfEventsAdded}
    logger.info(result)

    return result

if __name__ == '__main__':
    logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.FileHandler("debug.log"),
        logging.StreamHandler()
    ]
    )

    start = time.time()
    asyncio.run(mainNew())
    print('total: ', time.time() - start) #1.9