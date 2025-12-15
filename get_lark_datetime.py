from datetime import datetime, date

# 1. Date Calculation
base_date = date(1899, 12, 30)
current_date = datetime.now().date()
feishu_date_serial = (current_date - base_date).days

print(f"Base Date: 1899-12-30")
print(f"Current Date: {current_date.strftime('%Y/%m/%d')}")
print(f"Feishu Date Serial: {feishu_date_serial}")

# 2. Time Calculation
current_time = datetime.now()
hour = current_time.hour
minute = current_time.minute
second = current_time.second

# Calculate hour decimal
hour_decimal = hour + minute/60 + second/3600
# Calculate Feishu time serial
feishu_time_serial = hour_decimal / 24

print(f"Current Time: {current_time.strftime('%H:%M:%S')}")
print(f"Feishu Time Serial: {feishu_time_serial:.6f}")
