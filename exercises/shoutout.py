l = ["BHOOMI", "MAHI", "SHIVANI", "HARRY"]

import win32com.client as wincl

# Create the speech object
speak = wincl.Dispatch("SAPI.SpVoice")

for i in l:
    print(f"Shoutout to {i}")
    speak.Speak(f"Shoutout to {i}")
# This will work only on windows and doesn't work on replit because replit server work on linux



