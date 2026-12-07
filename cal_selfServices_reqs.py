import json
from datetime import datetime
import pytz
from urllib.request import urlopen
import logging
import asyncio
import aiohttp


logger = logging.getLogger(__name__)

#def getSelfServicesEventsOld():
#    URL = "https://selfservice.campus-dual.de/room/json?userid=3004373&hash=769b93c11349e8929b5851741cba63d5&start=1681382752&end=1688216461"
#    with urlopen(URL) as response:
#        text = response.read()
#    events = json.loads(text)
#    
#    selfservice_events = []
#    for event in events:
#        startDateTime = datetime.fromtimestamp(event['start']).strftime("%Y-%m-%dT%H:%M:%S+02:00")
#        endDateTime = datetime.fromtimestamp(event['end']).strftime("%Y-%m-%dT%H:%M:%S+02:00")
#
#        selfservice_events.append({'startDateTime': startDateTime, 
#                                   'endDateTime': endDateTime, 
#                                   'titel': event['title'], 
#                                   'description': ' ' + event['room'] + ' ' + event['instructor']})
#    
#    return selfservice_events

def is_dst(dt=None, timezone="UTC"):
    if dt is None:
        dt = datetime.utcnow()
    timezone = pytz.timezone(timezone)
    timezone_aware_date = timezone.localize(dt, is_dst=None)
    return timezone_aware_date.tzinfo._dst.seconds != 0

#def getSelfServicesEvents():
#    URL = "https://selfservice.campus-dual.de/room/json?userid=3004373&hash=769b93c11349e8929b5851741cba63d5&start=1675363790&end=1688216461"
#    with urlopen(URL) as response:
#        text = response.read()
#    events = json.loads(text)
#    
#    selfservice_events = []
#    for event in events:
#        startDateTime = datetime.fromtimestamp(event['start'])
#        endDateTime = datetime.fromtimestamp(event['end'])
#        if is_dst(dt=startDateTime, timezone='Europe/Berlin'): offset = "+02:00" 
#        else: offset = "+01:00"
#
#        selfservice_event = {'startDateTime': startDateTime.strftime("%Y-%m-%dT%H:%M:%S") + offset, 
#                           'endDateTime': endDateTime.strftime("%Y-%m-%dT%H:%M:%S") + offset, 
#                           'titel': event['title'], 
#                           'description': ' ' + event['room'] + ' ' + event['instructor']}
#        selfservice_events.append(selfservice_event)
#        logger.debug(f'selfservices_event: {selfservice_event}')
#
#    return selfservice_events

#def getSelfServicesEventsNew():
#    URL = "https://selfservice.campus-dual.de/room/json?userid=3004373&hash=769b93c11349e8929b5851741cba63d5&start=1675363790&end=1688216461"
#    with urlopen(URL) as response:
#        text = response.read()
#    events = json.loads(text)
#
#    selfservice_events = {}
#    for event in events:
#        startDateTime = datetime.fromtimestamp(event['start'])
#        if is_dst(dt=startDateTime, timezone='Europe/Berlin'): offset = "+02:00" 
#        else: offset = "+01:00"
#        startDateTime = startDateTime.strftime("%Y-%m-%dT%H:%M:%S") + offset
#        endDateTime = datetime.fromtimestamp(event['end']).strftime("%Y-%m-%dT%H:%M:%S") + offset
#
#        title = event['title']
#        #duplicate
#        if (startDateTime, title) in selfservice_events: 
#            existingEndDateTime, existingDescription = selfservice_events[(startDateTime, title)]
#            description = existingDescription + ' & ' + event['instructor']
#            logger.debug(f'Duplicate found and Combined: {description}')
#        else:
#            description = ' ' + event['room'] + ' ' + event['instructor']
#            logger.debug(f'selfservices_event loaded: {description}')
#        selfservice_events[(startDateTime, title)] = (endDateTime, description)
#    return selfservice_events

async def getSelfServicesEventsAsync(userID, userHash):
    logger.debug('requesting selfService data')
    URL = f'https://selfservice.campus-dual.de/room/json?userid={userID}&hash={userHash}&start=1704292816&end=1733233216'  #   1733233216

    async with aiohttp.ClientSession() as session:
        async with session.get(URL) as resp:
            events = await resp.json()
    logger.debug('processing selfService data')
    
    selfservice_events = {}
    for event in events:
        startDateTime = datetime.fromtimestamp(event['start'])
        if is_dst(dt=startDateTime, timezone='Europe/Berlin'): offset = "+02:00" 
        else: offset = "+01:00"
        startDateTime = startDateTime.strftime("%Y-%m-%dT%H:%M:%S") + offset
        endDateTime = datetime.fromtimestamp(event['end']).strftime("%Y-%m-%dT%H:%M:%S") + offset

        title = event['title']
        #duplicate
        if (startDateTime, title) in selfservice_events: 
            existingEndDateTime, existingDescription = selfservice_events[(startDateTime, title)]
            description = existingDescription + ' & ' + event['instructor']
            logger.debug(f'Duplicate found and Combined: {description}')
        else:
            description = ' ' + event['room'] + ' ' + event['instructor']
            logger.debug(f'selfservices_event loaded: {description}')
        selfservice_events[(startDateTime, title)] = (endDateTime, description)
    return selfservice_events