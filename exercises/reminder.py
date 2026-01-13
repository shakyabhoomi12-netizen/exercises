import time
from plyer import notification

while True:
   notification.notify(
      title="Please Drink Water Now!!",
      message= "Drinking Water Helps Your Body Stay Hydrated And Helps Your Body Function Properly.",
      timeout=60
      )


   time.sleep(60 * 60 * 2)
# this will remind you to drink water every 2 hours
#this will run only on vs code terminal

