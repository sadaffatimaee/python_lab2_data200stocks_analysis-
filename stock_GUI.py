from datetime import datetime
from os import path
from tkinter import *
from tkinter import ttk
from tkinter import messagebox, simpledialog, filedialog
import stock_data
from stock_class import Stock, DailyData
from utilities import clear_screen, display_stock_chart, sortStocks, sortDailyData


class StockApp:
    def __init__(self):
        self.stock_list = []

        if not path.exists("stocks.db"):
            stock_data.create_database()

        self.root = Tk()
        self.root.title("Sadaf's Stock Manager")
        self.root.geometry("900x600")
        self.root.configure(bg="#f5f5f5")

        self.menubar = Menu(self.root, bg="#fafafa", fg="#222")

        self.filemenu = Menu(self.menubar, tearoff=0, bg="#ffffff")
        self.filemenu.add_command(label="Load Data", command=self.load)
        self.filemenu.add_command(label="Save Data", command=self.save)
        self.filemenu.add_separator()
        self.filemenu.add_command(label="Exit", command=self.root.destroy)
        self.menubar.add_cascade(label="File", menu=self.filemenu)

        self.webmenu = Menu(self.menubar, tearoff=0, bg="#ffffff")
        self.webmenu.add_command(label="Scrape Data from Yahoo! Finance...", command=self.scrape_web_data)
        self.webmenu.add_command(label="Import CSV From Yahoo! Finance...", command=self.importCSV_web_data)
        self.menubar.add_cascade(label="Web", menu=self.webmenu)

        self.chartmenu = Menu(self.menubar, tearoff=0, bg="#ffffff")
        self.chartmenu.add_command(label="Display Stock Chart", command=self.display_chart)
        self.menubar.add_cascade(label="Charts", menu=self.chartmenu)

        self.root.config(menu=self.menubar)

        left_frame = Frame(self.root, bg="#ececec", padx=10, pady=10)
        left_frame.pack(side=LEFT, fill=Y)

        right_frame = Frame(self.root, bg="#f5f5f5")
        right_frame.pack(side=RIGHT, expand=True, fill=BOTH)

        Label(left_frame, text="Your Stocks", bg="#ececec", fg="#222", font=("Arial", 14, "bold")).pack(pady=10)

        self.stockList = Listbox(left_frame, width=25, height=25, bg="#ffffff", fg="#333", font=("Arial", 12))
        self.stockList.pack(padx=5, pady=10)
        self.stockList.bind('<<ListboxSelect>>', self.update_data)

        Label(left_frame, text="Select a stock to view details", bg="#ececec", fg="#666", font=("Arial", 9, "italic")).pack()

        self.tabs = ttk.Notebook(right_frame)

        self.mainTab = Frame(self.tabs, bg="#f5f5f5")
        self.historyTab = Frame(self.tabs, bg="#f9f9f9")
        self.reportTab = Frame(self.tabs, bg="#f9f9f9")

        self.tabs.add(self.mainTab, text="Main")
        self.tabs.add(self.historyTab, text="History")
        self.tabs.add(self.reportTab, text="Report")
        self.tabs.pack(expand=1, fill="both", padx=10, pady=10)

        self.headingLabel = Label(self.mainTab, text="Welcome to your Portfolio!", bg="#f5f5f5",
                                  fg="#333", font=("Helvetica", 18, "bold"))
        self.headingLabel.pack(pady=20)

        Label(self.historyTab, text="Price & Volume History", bg="#f9f9f9", fg="#222",
              font=("Arial", 14, "bold")).pack(pady=5)
        self.dailyDataList = Text(self.historyTab, width=80, height=20, bg="#ffffff", fg="#333")
        self.dailyDataList.pack(padx=10, pady=10)

        Label(self.reportTab, text="Stock Summary", bg="#f9f9f9", fg="#222",
              font=("Arial", 14, "bold")).pack(pady=5)
        self.stockReport = Text(self.reportTab, width=80, height=20, bg="#ffffff", fg="#333")
        self.stockReport.pack(padx=10, pady=10)

        self.root.mainloop()

    def load(self):
        self.stockList.delete(0, END)
        stock_data.load_stock_data(self.stock_list)
        sortStocks(self.stock_list)
        for stock in self.stock_list:
            self.stockList.insert(END, stock.symbol)
        messagebox.showinfo("Load Data", "Data Loaded Successfully!")

    def save(self):
        stock_data.save_stock_data(self.stock_list)
        messagebox.showinfo("Save Data", "Data Saved Successfully!")

    def update_data(self, evt):
        self.display_stock_data()

    def display_stock_data(self):
        symbol = self.stockList.get(self.stockList.curselection())
        for stock in self.stock_list:
            if stock.symbol == symbol:
                self.headingLabel.config(text=f"{stock.name} - {stock.shares} Shares")
                self.dailyDataList.delete("1.0", END)
                self.stockReport.delete("1.0", END)
                self.dailyDataList.insert(END, "Date\t\tPrice\t\tVolume\n")
                self.dailyDataList.insert(END, "------------------------------------------\n")
                for d in stock.DataList:
                    line = f"{d.date.strftime('%m/%d/%y')}\t${d.close:,.2f}\t{d.volume}\n"
                    self.dailyDataList.insert(END, line)

    def add_stock(self):
        new_stock = Stock(self.addSymbolEntry.get(), self.addNameEntry.get(),
                          float(str(self.addSharesEntry.get())))
        self.stock_list.append(new_stock)
        self.stockList.insert(END, self.addSymbolEntry.get())
        self.addSymbolEntry.delete(0, END)
        self.addNameEntry.delete(0, END)
        self.addSharesEntry.delete(0, END)

    def buy_shares(self):
        symbol = self.stockList.get(self.stockList.curselection())
        for stock in self.stock_list:
            if stock.symbol == symbol:
                stock.buy(float(self.updateSharesEntry.get()))
                self.headingLabel.config(text=f"{stock.name} - {stock.shares} Shares")
        messagebox.showinfo("Buy Shares", "Shares Purchased!")
        self.updateSharesEntry.delete(0, END)

    def sell_shares(self):
        symbol = self.stockList.get(self.stockList.curselection())
        for stock in self.stock_list:
            if stock.symbol == symbol:
                stock.sell(float(self.updateSharesEntry.get()))
                self.headingLabel.config(text=f"{stock.name} - {stock.shares} Shares")
        messagebox.showinfo("Sell Shares", "Shares Sold!")
        self.updateSharesEntry.delete(0, END)

    def delete_stock(self):
        symbol = self.stockList.get(self.stockList.curselection())
        self.stock_list = [s for s in self.stock_list if s.symbol != symbol]
        self.stockList.delete(self.stockList.curselection())
        self.headingLabel.config(text="Stock deleted.")
        messagebox.showinfo("Delete Stock", f"{symbol} deleted successfully.")

    def scrape_web_data(self):
        dateFrom = simpledialog.askstring("Starting Date", "Enter Starting Date (m/d/yy)")
        dateTo = simpledialog.askstring("Ending Date", "Enter Ending Date (m/d/yy)")
        try:
            stock_data.retrieve_stock_web(dateFrom, dateTo, self.stock_list)
        except Exception as e:
            messagebox.showerror("Cannot Get Data from Web", f"Error: {e}")
            return
        self.display_stock_data()
        messagebox.showinfo("Web Data", "Data Retrieved Successfully!")

    def importCSV_web_data(self):
        symbol = self.stockList.get(self.stockList.curselection())
        filename = filedialog.askopenfilename(
            title=f"Select {symbol} File to Import",
            filetypes=[('Yahoo Finance! CSV', '*.csv')]
        )
        if filename:
            stock_data.import_stock_web_csv(self.stock_list, symbol, filename)
            self.display_stock_data()
            messagebox.showinfo("Import Complete", f"{symbol} Import Complete!")

    def display_chart(self):
        symbol = self.stockList.get(self.stockList.curselection())
        display_stock_chart(self.stock_list, symbol)


def main():
    app = StockApp()


if __name__ == "__main__":
    main()
