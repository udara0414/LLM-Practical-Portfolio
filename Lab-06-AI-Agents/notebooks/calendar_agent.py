from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

BASE_DIR = Path(__file__).resolve().parent

SCOPES = ["https://www.googleapis.com/auth/calendar.events"]
CREDENTIALS_FILE = BASE_DIR / "credentials.json"
TOKEN_FILE = BASE_DIR / "token.json"

TIMEZONE = ZoneInfo("Asia/Colombo")


def authenticate_google_calendar():
    credentials = None

    if TOKEN_FILE.exists():
        credentials = Credentials.from_authorized_user_file(
            str(TOKEN_FILE), SCOPES
        )

    if not credentials or not credentials.valid:
        if credentials and credentials.expired and credentials.refresh_token:
            credentials.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                str(CREDENTIALS_FILE), SCOPES
            )
            credentials = flow.run_local_server(port=0)

        TOKEN_FILE.write_text(credentials.to_json())

    return build("calendar", "v3", credentials=credentials)


def create_event(service):
    print("\n--- Create Calendar Event ---")

    title = input("Event title: ")
    date = input("Date (YYYY-MM-DD): ")
    start_time = input("Start time (HH:MM): ")
    end_time = input("End time (HH:MM): ")

    start = datetime.fromisoformat(
        f"{date}T{start_time}"
    ).replace(tzinfo=TIMEZONE)

    end = datetime.fromisoformat(
        f"{date}T{end_time}"
    ).replace(tzinfo=TIMEZONE)

    if end <= start:
        print("Error: End time must be after start time.")
        return

    event = {
        "summary": title,
        "start": {
            "dateTime": start.isoformat(),
            "timeZone": "Asia/Colombo",
        },
        "end": {
            "dateTime": end.isoformat(),
            "timeZone": "Asia/Colombo",
        },
    }

    created_event = service.events().insert(
        calendarId="primary",
        body=event
    ).execute()

    print("\nEvent created successfully!")
    print("Event:", created_event.get("summary"))
    print("Link:", created_event.get("htmlLink"))


def check_today_schedule(service):
    print("\n--- Today's Schedule ---")

    now = datetime.now(TIMEZONE)
    start_of_day = now.replace(
        hour=0, minute=0, second=0, microsecond=0
    )
    end_of_day = start_of_day + timedelta(days=1)

    events_result = service.events().list(
        calendarId="primary",
        timeMin=start_of_day.isoformat(),
        timeMax=end_of_day.isoformat(),
        singleEvents=True,
        orderBy="startTime"
    ).execute()

    events = events_result.get("items", [])

    if not events:
        print("No events scheduled for today.")
        return

    for event in events:
        start = event["start"].get(
            "dateTime", event["start"].get("date")
        )
        print(f"- {start} : {event.get('summary', 'No title')}")


def main():
    if not CREDENTIALS_FILE.exists():
        print("Error: credentials.json not found!")
        return

    print("Connecting to Google Calendar...")

    try:
        service = authenticate_google_calendar()
        print("Google Calendar connected successfully!")

        while True:
            print("\n===== GOOGLE CALENDAR AGENT =====")
            print("1. Create New Event")
            print("2. Check Today's Schedule")
            print("3. Exit")

            choice = input("Choose an option: ")

            if choice == "1":
                create_event(service)
            elif choice == "2":
                check_today_schedule(service)
            elif choice == "3":
                print("Goodbye!")
                break
            else:
                print("Invalid option. Try again.")

    except Exception as error:
        print("Error:", error)


if __name__ == "__main__":
    main()