# Sales Spike Detection
# list of daily sales
sales = [1200, 1500, 900, 2200, 1400, 3000]
# calculating total sales
total_sales = 0
days = len(sales)

for amount in sales:
    total_sales += amount
# calculating average sales
average_sales = total_sales / days
# calculate spike threshold (30% above average)
spike_limit = average_sales * 1.3
# detect and display spike days
for i in range(len(sales)):
    if sales[i] > spike_limit:
        print("Day", i + 1, ":", sales[i])
