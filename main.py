#a prgram that list out all the month of the year using date module
import datetime
def list_months():
    months = []
    for month in range(1, 13):
        month_name = datetime.date(2024, month, 1).strftime('%B')
        months.append(month_name)
    return months
if __name__ == "__main__":
    months = list_months()
    for month in months:
        print(month)
        