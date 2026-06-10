import calendar
year = int(input("Enter the year: "))
start_month = input("Enter start month (number or name): ")
end_month = input("Enter end month (number or name): ")
month_names = {"january": 1, "february": 2, "march": 3, "april": 4, "may": 5, "june": 6,
               "july": 7, "august": 8, "september": 9, "october": 10, "november": 11, "december": 12}
if start_month.isdigit():
    start_month = int(start_month)
else:
    start_month = month_names.get(start_month.lower())
if end_month.isdigit():
    end_month = int(end_month)
else:
    end_month = month_names[end_month.lower()]
for m in range(start_month, end_month + 1):
    print(calendar.month(year, m))
    