import time

# Countdown from 100 seconds
seconds = 100

while seconds > 0:
    print(f"⏳ {seconds} seconds remaining...")
    time.sleep(2)  # wait for 1 second
    seconds -= 2

print("✅ Time's done!")
