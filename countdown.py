import time

# Countdown from 20 seconds
seconds = 20

while seconds > 0:
    print(f"⏳ {seconds} seconds remaining...")
    time.sleep(1)  # wait for 1 second
    seconds -= 1

print("✅ Time's up!")
