import datetime

now = datetime.datetime.now()
print("current date and time:", now)

today = datetime.date.today()
print("today date:", today)
print("year:", today.year)
print("month:", today.month)
print("day:", today.day)
print("formatted date:", now.strftime("%d-%m-%Y %H:%M:%S"))
