from datetime import datetime
import googleapiclient.discovery
import google.auth
import asyncio
import logging
logger = logging.getLogger(__name__)

SCOPES = ['https://www.googleapis.com/auth/calendar']
#calendar_id = 'aca378082914aa4f3bfd801dfa31857825123fcd690ec202764b400d779e799b@group.calendar.google.com'
# Preparation for Google API
def getCalendarEvents(credentialFilePath, calendarID):
    logger.debug('requesting googleCalendar data')
    gapi_creds = google.auth.load_credentials_from_file(credentialFilePath, SCOPES)[0]
    service = googleapiclient.discovery.build('calendar', 'v3', credentials=gapi_creds)
    
    now = datetime.fromtimestamp(1704292816).isoformat() + 'Z' # 'Z' indicates UTC time
    events_result = service.events().list(calendarId=calendarID, 
                                            timeMin=now,
                                            maxResults=500, 
                                            singleEvents=True,
                                            orderBy='startTime').execute()
    return events_result    

async def getCalendarEventsAsync(credentialFilePath, calendarID):
    def calendarEventsToDict(events_result):
        logger.debug('processing googleCalendar data')
        events = events_result.get('items', [])
        if not events:
            print('No upcoming events found.')

        cal_events = {}
        for event in events:
            cal_events[(event['start']['dateTime'], event['summary'])] = (event['end']['dateTime'], event['description'], event['id'])
        return cal_events
    
    result = await asyncio.to_thread(getCalendarEvents, credentialFilePath, calendarID)
    return calendarEventsToDict(result)

def addEventToCalendar(credentialFilePath, calendarID, summary, description, start, end):
    gapi_creds = google.auth.load_credentials_from_file(credentialFilePath, SCOPES)[0]
    service = googleapiclient.discovery.build('calendar', 'v3', credentials=gapi_creds)
    
    event_result = service.events().insert(calendarId=calendarID,
        body={
            "summary": summary,
            "description": description,
            "start": {"dateTime": start, "timeZone": 'Europe/Berlin'},
            "end": {"dateTime": end, "timeZone": 'Europe/Berlin'},
        }
    ).execute()

async def addEventToCalendarAsync(credentialFilePath, calendarID, summary, description, start, end):
    await asyncio.to_thread(addEventToCalendar, credentialFilePath, calendarID, summary, description, start, end)

def deleteAllEvents(credentialFilePath, calendarID):
    events = getCalendarEvents(credentialFilePath, calendarID)
    for event in events:
        eventID = event['id']
        logger.warning(f'Deleting Event: {eventID}')
        deleteEvent(credentialFilePath, calendarID, eventID)
 
def deleteEvent(credentialFilePath, calendarID, eventID):
    gapi_creds = google.auth.load_credentials_from_file(credentialFilePath, SCOPES)[0]
    service = googleapiclient.discovery.build('calendar', 'v3', credentials=gapi_creds)
    try:
        service.events().delete(calendarId=calendarID,
                                eventId=eventID).execute()
    except:
        print("Failed to delete event")

async def deleteEventAsync(credentialFilePath, calendarID, eventID):
    await asyncio.to_thread(deleteEvent, credentialFilePath, calendarID, eventID)