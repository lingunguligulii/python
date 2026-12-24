import datetime

event_name = input("Enter the event name: ")

year = int(input("Enter the event year: "))
month = int(input("Enter the event month: "))
day = int(input("Enter the event day: "))

event_date = datetime.date(year, month, day)

today = datetime.date.today()

days_remaining = (event_date - today).days

if days_remaining > 0:
    print(f"{event_name} is in {days_remaining} days!")

elif days_remaining == 0:
    print(f"{event_name} is today!")

else:
    print(f"{event_name} has already passed!")
