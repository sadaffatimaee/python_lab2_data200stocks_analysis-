#Helper Functions

import matplotlib.pyplot as plt
from os import system, name

def clear_screen():
    if name == "nt":
        _ = system("cls")
    else:
        _ = system("clear")

def sortStocks(stock_list):
    stock_list.sort(key=lambda s: s.symbol.upper())

def sortDailyData(stock_list):
    for s in stock_list:
        s.DataList.sort(key=lambda d: d.date)

def display_stock_chart(stock_list, symbol):
    match = None
    for s in stock_list:
        if s.symbol.upper() == symbol.upper():
            match = s
            break
    if not match or len(match.DataList) == 0:
        print("No data available for", symbol)
        return

    dates = [d.date for d in match.DataList]
    prices = [d.close for d in match.DataList]

    plt.figure(figsize=(8, 4))
    plt.plot(dates, prices, marker="o", linestyle="-", color="b", label=match.symbol)
    plt.title(f"{match.name} ({match.symbol}) Price History")
    plt.xlabel("Date")
    plt.ylabel("Closing Price ($)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()
