import datetime
import openai
 # 1. Schedule Meeting dummy calendar event)

def scheduling_meeting(event_title, start_time, duration_minutes=30):
end_time = start_time + date_time.timedelta(minutes=duration_minutes)
    event = {
        "title": event_title,
        "start_time": start_time.strftime("%Y-%m-% %H:%M"),
        "end": end_time.strftime("%Y-%m-%d %H:%M"),
    
    }
    print(f" Meeting scheduled:{event}")
    return event

# 2.  send Reminder (cosole simlation)
def send_reminder(event):
    print(f"Reminder:'{event['title']}' starts at {event['start']}!")

# 3. Dummmy Transcript (pretend this came from a transcript API)
dummy_transcript = """
Alice : let's finish the project by friday. 
Bob : i'll handle the front end work.
Charlie : I'll take care of backend APIs.
Alice : I'll prepare the slides for the client demo.
"""
# 4. summarize notes using GPT
def summarize_transcript(transcript):
    prompt = F"sumarize te following transcript into key deicsions into action items :\n\n{transcript}"
    response = openai.chatcompletion.create(
        model="gpt"4-turbo",
        messages=[{"role": "user", "content": prompt}]
          )
    return respose["choices"][0]["message"]["contet"]

# ==== MAIN WORKFLOW ====
if __name__== "__main__":
    openai_api.key = "your _openai_api_key_here" # Add your API key here

    # step 1: scedule a mmeeting
    start = datetime.datetime.now() + datetime.timedelta(minutes=30) # 30 mins from now
    meeting = schedule_meeting("Turn sync", start)

    # step 2: sed a remminder
    send_reminder(meeting)
    
    # step 3 & 4: sumarize transcript
    summary = summarize_transcript(dumy_transcript)
    print("\n meeting Notes:")
    print(summmary)


