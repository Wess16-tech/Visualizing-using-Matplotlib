import matplotlib.pyplot as plt
import numpy as np

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
sales = [1500, 1800, 1700, 1600, 2000, 2200, 2100, 2300, 2500, 2400, 2600, 2700]

def sales_line_chart():
    plt.plot(months, sales, marker='o', color='b')
    plt.xlabel("Months")
    plt.ylabel("Sales")
    plt.title("Monthly Sales Line Chart")
    plt.grid(True)
    plt.show()
sales_line_chart()