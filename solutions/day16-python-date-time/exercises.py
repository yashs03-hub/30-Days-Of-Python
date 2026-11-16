# Day 16: Python date time

from datetime import date, datetime, timedelta

# 1. Current day, month, year, hour, minute, timestamp
now = datetime.now()
day = now.day
month = now.month
year = now.year
hour = now.hour
minute = now.minute
second = now.second
timestamp = now.timestamp()
print(day)
print(month)
print(year)
print(hour)
print(minute)
print(second)
print(timestamp)

# 2. Format the current date
formatted_date = now.strftime("%m/%d/%Y, %H:%M:%S")
print(formatted_date)

# 3. "5 December, 2019" -> datetime
date_string = "5 December, 2019"
parsed_date = datetime.strptime(date_string, "%d %B, %Y")
print(parsed_date)

# 4. Time difference between now and next New Year's Day
next_new_year = datetime(year + 1, 1, 1, 0, 0, 0)
time_to_new_year = next_new_year - now
print(next_new_year.strftime('%Y-%m-%d'))
print(
    f"Difference:    {time_to_new_year.days} days, "
    f"{time_to_new_year.seconds // 3600} hours, and "
    f"{(time_to_new_year.seconds // 60) % 60} minutes"
)

# 5. Time difference between 1 January 1970 and now
unix_epoch = datetime(1970, 1, 1, 0, 0, 0)
time_since_epoch = now - unix_epoch
print(time_since_epoch)
print(time_since_epoch.days)
print(f"{time_since_epoch.total_seconds():,.2f} seconds")

# 6. What can the datetime module be used for?
# - Time series analysis
# - Timestamping activities/events in an application
# - Scheduling/dating posts on a blog
