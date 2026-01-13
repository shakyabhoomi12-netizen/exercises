import time
timestamp=(time.strftime('%H:%M:%S'))
print(timestamp)
timestamp=(time.strftime('%H'))
hour=int(timestamp)
print(timestamp)
timestamp=(time.strftime('%M'))
print(timestamp)
timestamp=(time.strftime('%S'))
print(timestamp)
# https://docs.python.org/3/library/time.html#time.strftime
if(hour>=0 and hour<12):
    print("Good Morning Ma'am!")
elif(hour>=12 and hour<17):
    print("Good Afternoon Ma'am!")
elif(hour>=17 and hour<0):
    print("Good Evening Ma'am!")