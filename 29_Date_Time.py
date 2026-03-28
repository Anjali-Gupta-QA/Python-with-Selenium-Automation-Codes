import datetime

now = datetime.datetime.now()
print(now)
print(now.hour)
print(now.month)
print(now.year)
print(now.minute)
print(now.day)

today = datetime.date.today()

now = datetime.datetime.now()
print(today)
print(now)


print(now.hour,":",  now.minute)