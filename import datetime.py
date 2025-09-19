import datetime
import openai

# 1. Schedule Meeting (dummy calendar event)
def schedule_meeting(event_title, start_time, duration_minutes=30):
    end_time = start_time + datetime.timedelta(minutes=duration_minutes)
    event = {
        "title": event_title,
        "start": start_time.strftime("%Y-%m-%d %H:%M"),
        "end": end_time.strftime("%Y-%m-%d %H:%M"),
    }
    print(f"Meeting scheduled: {event}")
    return event

# 2. Send Reminder (console simulation)
def send_reminder(event):
    print(f"Reminder: '{event['title']}' starts at {event['start']}!")

# 3. Dummy Transcript (pretend this came from a transcript API)x
dummy_transcript = """
Alice: let's finish the project by Friday.
Bob: I'll handle the front end work.
Charlie: I'll take care of backend APIs.
Alice: I'll prepare the slides for the client demo.
"""

# 4. Summarize notes using GPT
def summarize_transcript(transcript):
    prompt = f"Summarize the following transcript into key decisions and action items:\n\n{transcript}"
    response = openai.ChatCompletion.create(
        model="gpt-4-turbo",
        messages=[{"role": "user", "content": prompt}]
    )
    return response["choices"][0]["message"]["content"]

# ==== MAIN WORKFLOW ====

if __name__ == "__main__":
    openai.api_key =   # pip install openai Replace with your actual OpenAI API key

    # Step 1: Schedule a meeting
    start = datetime.datetime.now() + datetime.timedelta(minutes=30)  # 30 mins from now
    meeting = schedule_meeting("Turn sync", start)

    # Step 2: Send a reminder
    send_reminder(meeting)

    # Step 3 & 4: Summarize transcript
    summary = summarize_transcript(dummy_transcript)
    print("\nMeeting Notes:")
    print(summary)


