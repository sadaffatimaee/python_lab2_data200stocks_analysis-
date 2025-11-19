from datetime import datetime
from stock_class import Stock, DailyData
from utilities import clear_screen, display_stock_chart, sortStocks, sortDailyData
from os import path
import stock_data


def main_menu(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Stock Analyzer ---")
        print("1 - Manage Stocks (Add, Update, Delete, List)")
        print("2 - Add Daily Stock Data (Date, Price, Volume)")
        print("3 - Show Report")
        print("4 - Show Chart")
        print("5 - Manage Data (Save, Load, Retrieve/Import)")
        print("0 - Exit Program")
        option = input("Enter Menu Option: ").strip()

        if option == "1":
            manage_stocks(stock_list)
        elif option == "2":
            add_stock_data(stock_list)
        elif option == "3":
            display_report(stock_list)
        elif option == "4":
            display_chart(stock_list)
        elif option == "5":
            manage_data(stock_list)
        elif option == "0":
            clear_screen()
            print("Goodbye")
        else:
            print("*** Invalid Option - Try again ***")
            input("Press Enter to continue...")


def manage_stocks(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Manage Stocks ---")
        print("1 - Add Stock")
        print("2 - Update Shares (Buy/Sell)")
        print("3 - Delete Stock")
        print("4 - List Stocks")
        print("0 - Back to Main Menu")
        option = input("Enter Menu Option: ").strip()

        if option == "1":
            add_stock(stock_list)
        elif option == "2":
            update_shares(stock_list)
        elif option == "3":
            delete_stock(stock_list)
        elif option == "4":
            list_stocks(stock_list)
        elif option == "0":
            return
        else:
            print("*** Invalid Option - Try again ***")
            input("Press Enter to continue...")


def add_stock(stock_list):
    clear_screen()
    symbol = input("Enter stock symbol (e.g., AAPL): ").upper().strip()
    name = input("Enter company name: ").strip()
    try:
        shares = float(input("Enter number of shares: ").strip())
    except ValueError:
        print("Invalid number for shares.")
        input("Press Enter to continue...")
        return

    for s in stock_list:
        if s.symbol == symbol:
            print("Stock already exists in list.")
            input("Press Enter to continue...")
            return

    stock_list.append(Stock(symbol, name, shares))
    sortStocks(stock_list)
    print("Stock added.")
    input("Press Enter to continue...")


def update_shares(stock_list):
    clear_screen()
    print("1 - Buy Shares")
    print("2 - Sell Shares")
    print("0 - Back")
    option = input("Enter Menu Option: ").strip()

    if option == "1":
        buy_stock(stock_list)
    elif option == "2":
        sell_stock(stock_list)
    else:
        return


def buy_stock(stock_list):
    clear_screen()
    if not stock_list:
        print("No stocks available.")
        input("Press Enter to continue...")
        return

    print("Stock List: [", " ".join([s.symbol for s in stock_list]), "]")
    symbol = input("Enter stock symbol to buy: ").upper().strip()
    match = _find_stock(stock_list, symbol)
    if not match:
        print("Symbol not found.")
        input("Press Enter to continue...")
        return

    try:
        qty = float(input("Enter number of shares to buy: ").strip())
        match.buy(qty)
        print("Shares purchased.")
    except ValueError:
        print("Invalid quantity.")
    input("Press Enter to continue...")


def sell_stock(stock_list):
    clear_screen()
    if not stock_list:
        print("No stocks available.")
        input("Press Enter to continue...")
        return

    print("Stock List: [", " ".join([s.symbol for s in stock_list]), "]")
    symbol = input("Enter stock symbol to sell: ").upper().strip()
    match = _find_stock(stock_list, symbol)
    if not match:
        print("Symbol not found.")
        input("Press Enter to continue...")
        return

    try:
        qty = float(input("Enter number of shares to sell: ").strip())
        match.sell(qty)
        print("Shares sold.")
    except ValueError:
        print("Invalid quantity.")
    input("Press Enter to continue...")


def delete_stock(stock_list):
    clear_screen()
    if not stock_list:
        print("No stocks available.")
        input("Press Enter to continue...")
        return

    print("Stock List: [", " ".join([s.symbol for s in stock_list]), "]")
    symbol = input("Enter stock symbol to delete: ").upper().strip()
    before = len(stock_list)
    stock_list[:] = [s for s in stock_list if s.symbol != symbol]
    if len(stock_list) < before:
        print("Stock deleted.")
    else:
        print("Symbol not found.")
    input("Press Enter to continue...")


def list_stocks(stock_list):
    clear_screen()
    if not stock_list:
        print("(none)")
    else:
        for s in stock_list:
            print(f"{s.symbol} - {s.name} - Shares: {s.shares}")
    input("Press Enter to continue...")


def add_stock_data(stock_list):
    clear_screen()
    if not stock_list:
        print("No stocks available.")
        input("Press Enter to continue...")
        return

    print("Stock List: [", " ".join([s.symbol for s in stock_list]), "]")
    symbol = input("Enter stock symbol: ").upper().strip()
    match = _find_stock(stock_list, symbol)
    if not match:
        print("Symbol not found.")
        input("Press Enter to continue...")
        return

    try:
        date_str = input("Enter date (MM/DD/YY): ").strip()
        dt = datetime.strptime(date_str, "%m/%d/%y")
        price = float(input("Enter closing price: ").strip())
        volume = float(input("Enter volume: ").strip())
        match.add_data(DailyData(dt, price, volume))
        sortDailyData(stock_list)
        print("Daily data added.")
    except ValueError:
        print("Invalid input.")
    input("Press Enter to continue...")


def display_report(stock_list):
    clear_screen()
    if not stock_list:
        print("(no stocks)")
    else:
        for stock in stock_list:
            count = len(stock.DataList)
            if count == 0:
                print(f"{stock.symbol} - {stock.name} | Shares: {stock.shares} | No data")
                continue
            prices = [d.close for d in stock.DataList]
            hi = max(prices)
            lo = min(prices)
            avg = sum(prices) / len(prices)
            print(f"{stock.symbol} - {stock.name} | Shares: {stock.shares}")
            print(f"  Records: {count} | Low: ${lo:.2f}  High: ${hi:.2f}  Avg: ${avg:.2f}")
    input("Press Enter to continue...")


def display_chart(stock_list):
    clear_screen()
    if not stock_list:
        print("No stocks available to chart.")
        input("Press Enter to continue...")
        return

    print("Stock List: [", " ".join([s.symbol for s in stock_list]), "]")
    symbol = input("Enter stock symbol to chart: ").upper().strip()
    display_stock_chart(stock_list, symbol)
    input("Press Enter to continue...")


def manage_data(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Manage Data ---")
        print("1 - Save Data to Database")
        print("2 - Load Data from Database")
        print("3 - Retrieve from Web (All Stocks)")
        print("4 - Import CSV (Yahoo! Finance)")
        print("0 - Back")
        option = input("Enter Menu Option: ").strip()

        if option == "1":
            stock_data.save_stock_data(stock_list)
            print("Data saved.")
            input("Press Enter to continue...")
        elif option == "2":
            stock_data.load_stock_data(stock_list)
            print("Data loaded.")
            input("Press Enter to continue...")
        elif option == "3":
            retrieve_from_web(stock_list)
        elif option == "4":
            import_csv(stock_list)
        elif option == "0":
            return
        else:
            print("Invalid option.")
            input("Press Enter to continue...")


def retrieve_from_web(stock_list):
    clear_screen()
    if not stock_list:
        print("No stocks available.")
        input("Press Enter to continue...")
        return
    start = input("Enter starting date (MM/DD/YY): ").strip()
    end = input("Enter ending date (MM/DD/YY): ").strip()
    try:
        count = stock_data.retrieve_stock_web(start, end, stock_list)
        print(f"Data retrieved successfully. Records added: {count}")
    except Exception as e:
        print(f"Error retrieving data: {e}")
    input("Press Enter to continue...")


def import_csv(stock_list):
    clear_screen()
    if not stock_list:
        print("No stocks available.")
        input("Press Enter to continue...")
        return
    print("Available Stocks: [", " ".join([s.symbol for s in stock_list]), "]")
    symbol = input("Enter stock symbol: ").upper().strip()
    filename = input("Enter CSV filename (with .csv): ").strip()
    try:
        stock_data.import_stock_web_csv(stock_list, symbol, filename)
        print(f"CSV imported successfully for {symbol}.")
    except Exception as e:
        print(f"Error importing CSV: {e}")
    input("Press Enter to continue...")


def _find_stock(stock_list, symbol):
    for s in stock_list:
        if s.symbol == symbol:
            return s
    return None


def main():
    if not path.exists("stocks.db"):
        stock_data.create_database()
    stock_list = []
    main_menu(stock_list)


if __name__ == "__main__":
    main()
