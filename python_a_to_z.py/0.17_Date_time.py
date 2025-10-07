import datetime as dt

a = dt.datetime.now()

print(a,'\n')

# Get current date and time

current_datetime = dt.datetime.now()
print("Current Date and Time:", current_datetime,'\n')

# Format the date and time

formatted_datetime = current_datetime.strftime("%Y-%m-%d %H:%M:%S")
print("Formatted Date and Time:", formatted_datetime)
