
from dal.clinic_dal import CheckAddDay, CheckDeleteDay, CheckAddDept, CheckDeleteDept, CheckAddSettel, CheckDeleteSettel, CheckEditUser,CheckAddPattient, CheckDeletePattient,CheckEditDay, CheckAdddDeliveryDay, CheckDeleteDelivery,CheckDeleteDeliveryDay, CheckAddDelivery
from tkinter import LabelFrame , Checkbutton ,Listbox, Text,messagebox, Tk, Label, Frame,Entry, TOP, LEFT, RIGHT, BOTTOM, PhotoImage, X,NO, Y, BOTH, Button, W, Toplevel, READABLE, StringVar, END
from tkinter.ttk import Combobox, Scrollbar, Treeview
import tkinter.messagebox as msg
from tkinter import ttk
import sqlite3
import os
import jdatetime
from datetime import datetime
import threading
from collections import defaultdict
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
import matplotlib.dates as mdates
from matplotlib.ticker import FuncFormatter, StrMethodFormatter
from pathlib import Path


def admin_form(database, color1, color2, color3):

    def book_click():

        

        for widgets in rbutton_frame.winfo_children():
            widgets.destroy()

        for widgets in table_frame.winfo_children():
            widgets.destroy()

        for widgets in title_frame.winfo_children():
                widgets.destroy()

        for widgets in main_entry_frame.winfo_children():
            widgets.destroy()

        #region grid

        scrollbar_y = Scrollbar(master=table_frame, orient="vertical")
        scrollbar_y.pack(side=LEFT, fill=Y, pady=10, padx=(10,0))

        

        style = ttk.Style()
        style.configure("Alt.Treeview", rowheight=48, font=("Dubai", 14))  # فونت داده‌ها
        style.configure("Alt.Treeview.Heading", font=("Dubai", 15)) 
        table = Treeview(table_frame, show="headings", height=100, style="Alt.Treeview")
        


        table.pack(padx=(0,10), pady=10, fill=BOTH)

        scrollbar_y["command"] = table.yview
        table.tag_configure('evenrow', background='#f0f0f0')  # خاکستری روشن
        table.tag_configure('oddrow', background='#d0d0d0') 

        #endregion

        for item in table.get_children():
            table.delete(item)


        def show_table():

            

            for item in table.get_children():
                table.delete(item)

            data=[]

            DATABASE_DIR = 'database'
            DATABASE_PATH = os.path.join(DATABASE_DIR, 'poranian.db')
            connection = sqlite3.connect(DATABASE_PATH)
            cursor = connection.cursor()
            cursor.execute('''
            CREATE TABLE IF NOT EXISTS day (
                date BLOB NOT NULL,
                cash INTEGER,
                pose INTEGER
            )
            ''')
            cursor.execute("""
                SELECT date, cash, pose
                FROM day
                ORDER BY CAST(date AS TEXT) ASC;   
            """)
            rows = cursor.fetchall()
            cursor.close()

            for row in rows:
                
                row = list(row)
                row.insert(0,'پورانیان')
                row = tuple(row)
                data.append(row)  

            DATABASE_DIR = 'database'
            DATABASE_PATH = os.path.join(DATABASE_DIR, 'toroski.db')
            connection = sqlite3.connect(DATABASE_PATH)
            cursor = connection.cursor()
            cursor.execute('''
            CREATE TABLE IF NOT EXISTS day (
                date BLOB NOT NULL,
                cash INTEGER,
                pose INTEGER
            )
            ''')
            cursor.execute("""
                SELECT date, cash, pose
                FROM day
                ORDER BY CAST(date AS TEXT) ASC;   
            """)
            rows = cursor.fetchall()
            cursor.close()


            for row in rows:
                
                row = list(row)
                row.insert(0,'طرسکی/عرب')
                row = tuple(row)
                data.append(row)  

            data_sorted = sorted(
                data,
                key=lambda r: tuple(map(int, r[1].split("-")[::-1])),
                reverse=True
            )

            for i, row in enumerate(data_sorted):
                number = i+1
                user = row[0]
                date = row[1]
                cash = row[2]
                pose = row[3]
                cash_ = int(str(pose).replace(",", "").strip())
            

                pose_ = int(str(cash).replace(",", "").strip())

                sum_ = cash_ + pose_
                sum_ = f'{sum_: ,}'
                
                tag = 'oddrow' if i % 2 == 0 else 'evenrow'
                table.insert("", "end", values=(sum_, pose, cash, date,user, number), tags=(tag,))

       



        book_label= ttk.Label(
            master=title_frame,
            text='دفتر',
            font=("Dubai", 15, 'bold'),
            compound=TOP,
            background=color3

        )
        book_label.pack(side=TOP, pady=(5,0),  fill=Y)

        #region button

        button = Button(
        rbutton_frame, 
            text="دفتر", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12),
            command= book_click,
            width=20)
        button.pack(pady=(30,10), padx=0)

        button = Button(
            rbutton_frame, 
            text="بدهی ها", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= debt_click,
            width=20)
        button.pack(pady=(0,10))

        button = Button(
            rbutton_frame, 
            text='موجودی انبار', 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= storage_click,
            width=20)
        button.pack(pady=(0,10))

        button = Button(
            rbutton_frame, 
            text="تحویل انبار", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= delivery,
            width=20)
        button.pack(pady=(0,10))

        button = Button(
            rbutton_frame, 
            text="کاربر ها", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= users_click,
            width=20)
        button.pack(pady=(0,10))

        button = Button(
            rbutton_frame, 
            text="درآمد و فروش", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= income_click,
            width=20)
        button.pack(pady=(0,10))

    
        #endregion

        #region frame

        button_entry_frame = Frame(master=main_entry_frame, height=30, width=300, bg=color3)
        button_entry_frame.pack(side=LEFT, fill=Y)
        button_entry_frame.propagate(False)

        entry_frame = Frame(master=main_entry_frame, height=30, width=400, bg=color3)
        entry_frame.pack(side=LEFT, fill=Y)
        entry_frame.propagate(False)

        title_entry_frame = Frame(master=entry_frame, height=50, width=200, bg=color3)
        title_entry_frame.pack(side=TOP)
        title_entry_frame.propagate(False)

        box_entry_frame = Frame(master=entry_frame, height=40, width=190, bg=color3)
        box_entry_frame.pack(side=TOP)
        box_entry_frame.propagate(False)

        #endregion

        #region table

        table['columns'] = ('6','5','4','3', '2', '1')

        table.column('#0', width=0, stretch=NO)
        table.column('6', width=250, anchor='center')
        table.column('5', width=150, anchor='center')
        table.column('4', width=150, anchor='center')
        table.column('3', width=150, anchor='center') 
        table.column('2', width=150, anchor='center') 
        table.column('1', width=5, anchor='center')

        table.heading('#0', text='', anchor='center') 
        table.heading('6', text='درآمد کل', anchor='center') 
        table.heading('5', text="پوز", anchor='center') 
        table.heading('4', text='نقد', anchor='center')
        table.heading('3', text='تاریخ', anchor='center')
        table.heading('2', text='کاربر', anchor='center')
        table.heading('1', text='#', anchor='center')

        #endregion

        
        table.pack(padx=(0,10), pady=10, fill=BOTH)
        table.bind("<Double-1>", lambda e, t=table: click_open_day(e, t))
         

        show_table()

    def click_open_day(event, table):


        def show_table():

            for item in table.get_children():
                table.delete(item)

            if id_user == 'طرسکی/عرب':
                database_user = 'toroski'
            elif id_user == 'پورانیان':
                database_user = 'poranian'

            DATABASE_DIR = 'database'
            DATABASE_PATH = os.path.join(DATABASE_DIR, f'{database_user}.db')
            connection = sqlite3.connect(DATABASE_PATH)
            cursor = connection.cursor()
            cursor.execute(f"""
                SELECT med, amount, cash
                FROM '{id_date}'
            """)
            rows = cursor.fetchall()

            data=[]


            for row in rows:

                data.append(row) 

            data = list(map(list, data))

            
            AMOUNT_IS_UNIT_PRICE = False

            def to_int_amount(s: str) -> int:
                s = str(s).strip()
                s = s.replace(",", "").replace("−", "-").replace("–", "-").replace("—", "-")
                return int(s)

            def aggregate_drugs(rows):
                
                totals = {}   
                order = []    
                for name, qty, amount_str in rows:
                    if name in ('تسویه', 'تشکیل پرونده'):

                        amount = to_int_amount(amount_str)

                        if name not in totals:
                            totals[name] = {"qty": qty, "amount": line_total}
                            order.append(name)
                        else:
                            
                            totals[name]["amount"] += line_total
                        
                    else:  

                        qty = int(qty)
                        amount = to_int_amount(amount_str)
                        line_total = (qty * amount) if AMOUNT_IS_UNIT_PRICE else amount

                        if name not in totals:
                            totals[name] = {"qty": qty, "amount": line_total}
                            order.append(name)
                        else:
                            totals[name]["qty"]    += qty
                            totals[name]["amount"] += line_total

                final_list = [[name, totals[name]["qty"], totals[name]["amount"]] for name in order]
                return final_list

            final_list = aggregate_drugs(data)             

                
                        
            for i, row in enumerate(final_list):
                number = i+1
                med = row[0]
                amount = row[1]
                cash = f'{row[2]:,}'

                tag = 'oddrow' if i % 2 == 0 else 'evenrow'
                table.insert("", "end", values=( cash, amount, med, number), tags=(tag,))
        
        selected_item = table.focus()   
        item_values = table.item(selected_item, 'values')

        id_date = item_values[3]
        id_user = item_values[4]


        for widgets in title_frame.winfo_children():
                widgets.destroy()

        for widgets in rbutton_frame.winfo_children():
                widgets.destroy()

        for widgets in main_entry_frame.winfo_children():
            widgets.destroy()

        for widgets in table_frame.winfo_children():
            widgets.destroy()

        #region grid

        scrollbar_y = Scrollbar(master=table_frame, orient="vertical")
        scrollbar_y.pack(side=LEFT, fill=Y, pady=10, padx=(10,0))

        

        style = ttk.Style()
        style.configure("Alt.Treeview", rowheight=48, font=("Dubai", 14))  # فونت داده‌ها
        style.configure("Alt.Treeview.Heading", font=("Dubai", 15)) 
        table = Treeview(table_frame, show="headings", height=100, style="Alt.Treeview")
        


        table.pack(padx=(0,10), pady=10, fill=BOTH)

        scrollbar_y["command"] = table.yview
        table.tag_configure('evenrow', background='#f0f0f0')  # خاکستری روشن
        table.tag_configure('oddrow', background='#d0d0d0') 

        #endregion

        for item in table.get_children():
            table.delete(item)

        #region first

        title1_frame = Frame(master=title_frame, height=50, width=140, bg=color3)
        title1_frame.pack(side=RIGHT, fill=Y)
        title1_frame.propagate(False)

        title_label= ttk.Label(
            master=title1_frame,
            text=id_user,
            font=("Dubai", 14, 'bold'),
            compound=TOP,
            background=color3

        )
        title_label.pack(side=LEFT, pady=(5,0),  fill=Y)

        title2_frame = Frame(master=title_frame, height=50, width=210, bg=color3)
        title2_frame.pack(side=RIGHT, fill=Y, padx=(10,0))
        title2_frame.propagate(False)


        title_label= ttk.Label(
            master=title2_frame,
            text=id_date,
            font=("Dubai", 14, 'bold'),
            compound=TOP,
            background=color3

        )
        title_label.pack(side=RIGHT, pady=(5,0),  fill=Y, padx=(0,10))


        table['columns'] = ('4','3', '2', '1')

        table.column('#0', width=0, stretch=NO)
        table.column('4', width=150, anchor='center')
        table.column('3', width=150, anchor='center')
        table.column('2', width=150, anchor='center') 
        table.column('1', width=5, anchor='center')

        table.heading('#0', text='', anchor='center') 
        table.heading('2', text='دارو', anchor='center') 
        table.heading('3', text="تعداد", anchor='center') 
        table.heading('4', text='مبلغ', anchor='center')
        table.heading('1', text='#', anchor='center')
        table.pack(padx=(0,10), pady=10, fill=BOTH)
        table.unbind("<Double-1>")



        #endregion

        #region frame

        right_entry_frame = Frame(master=main_entry_frame, height=30, width=600, bg=color3)
        right_entry_frame.pack(side=RIGHT, fill=Y, padx=(0,60))
        right_entry_frame.propagate(False)

        title_entry_frame = Frame(master=right_entry_frame, height=100, width=600, bg=color3)
        title_entry_frame.pack(side=TOP, fill=Y)
        title_entry_frame.propagate(False)

        box_entry_frame = Frame(master=right_entry_frame, height=30, width=600, bg=color3)
        box_entry_frame.pack(side=TOP, fill=Y)
        box_entry_frame.propagate(False)

        


        #endregion

        #region button

        
        button = Button(
            rbutton_frame, 
            text="دفتر", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12),
            command= book_click,
            width=20)
        button.pack(pady=(30,10), padx=0)

        button = Button(
            rbutton_frame, 
            text="بدهی ها", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= debt_click,
            width=20)
        button.pack(pady=(0,10))

        button = Button(
            rbutton_frame, 
            text='موجودی انبار', 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= storage_click,
            width=20)
        button.pack(pady=(0,10))

        button = Button(
            rbutton_frame, 
            text="تحویل انبار", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= delivery,
            width=20)
        button.pack(pady=(0,10))

        button = Button(
            rbutton_frame, 
            text="کاربر ها", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= users_click,
            width=20)
        button.pack(pady=(0,10))

        button = Button(
            rbutton_frame, 
            text="درآمد و فروش", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= income_click,
            width=20)
        button.pack(pady=(0,10))


        button = Button(
            rbutton_frame, 
            text="بازگشت", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12),
            command= book_click,
            width=10)
        button.pack(side = TOP, pady=50, padx=0)


        #endregion

        show_table()
    
    def debt_click():

        def show_table():

            for item in table.get_children():
                table.delete(item)

            DATABASE_DIR = 'database'
            DATABASE_PATH = os.path.join(DATABASE_DIR, 'toroski.db')
            connection = sqlite3.connect(DATABASE_PATH)
            cursor = connection.cursor()
            cursor.execute('''
            CREATE TABLE IF NOT EXISTS dept (
                name BLOB NOT NULL,
                cash INTEGER
            )
            ''')
            cursor.execute(f'SELECT * FROM dept')
            rows = cursor.fetchall()

            data=[]


            for row in rows:

                row = list(row)
                row.insert(0,'طرسکی/عرب')
                row = tuple(row)
                data.append(row)   


            DATABASE_DIR = 'database'
            DATABASE_PATH = os.path.join(DATABASE_DIR, 'poranian.db')
            connection = sqlite3.connect(DATABASE_PATH)
            cursor = connection.cursor()
            cursor.execute('''
            CREATE TABLE IF NOT EXISTS dept (
                name BLOB NOT NULL,
                cash INTEGER
            )
            ''')
            cursor.execute(f'SELECT * FROM dept')
            rows = cursor.fetchall()


            for row in rows:

                row = list(row)
                row.insert(0,"پورانیان")
                row = tuple(row)
                data.append(row)

            for i, row in enumerate(data):
                number = i+1
                user = row[0]
                name = row[1]
                cash = row[2]

                tag = 'oddrow' if i % 2 == 0 else 'evenrow'
                table.insert("", "end", values=(cash, name,user, number), tags=(tag,))
        


        for widgets in rbutton_frame.winfo_children():
            widgets.destroy()

        for widgets in title_frame.winfo_children():
                widgets.destroy()

        for widgets in main_entry_frame.winfo_children():
            widgets.destroy()

        for widgets in table_frame.winfo_children():
            widgets.destroy()

        #region grid

        scrollbar_y = Scrollbar(master=table_frame, orient="vertical")
        scrollbar_y.pack(side=LEFT, fill=Y, pady=10, padx=(10,0))

        

        style = ttk.Style()
        style.configure("Alt.Treeview", rowheight=48, font=("Dubai", 14))  # فونت داده‌ها
        style.configure("Alt.Treeview.Heading", font=("Dubai", 15)) 
        table = Treeview(table_frame, show="headings", height=100, style="Alt.Treeview")
        


        table.pack(padx=(0,10), pady=10, fill=BOTH)

        scrollbar_y["command"] = table.yview
        table.tag_configure('evenrow', background='#f0f0f0')  # خاکستری روشن
        table.tag_configure('oddrow', background='#d0d0d0') 

        #endregion

        for item in table.get_children():
            table.delete(item)


        #region frame

        button_entry_frame = Frame(master=main_entry_frame, height=30, width=300, bg=color3)
        button_entry_frame.pack(side=LEFT, fill=Y)
        button_entry_frame.propagate(False)

        entry_frame = Frame(master=main_entry_frame, height=30, width=400, bg=color3)
        entry_frame.pack(side=LEFT, fill=Y)
        entry_frame.propagate(False)

        title_entry_frame = Frame(master=entry_frame, height=50, width=200, bg=color3)
        title_entry_frame.pack(side=TOP)
        title_entry_frame.propagate(False)

        box_entry_frame = Frame(master=entry_frame, height=40, width=190, bg=color3)
        box_entry_frame.pack(side=TOP)
        box_entry_frame.propagate(False)

        

        #endregion

        

        book_label= ttk.Label(
            master=title_frame,
            text='بدهی ها',
            font=("Dubai", 15, 'bold'),
            compound=TOP,
            background=color3

        )
        book_label.pack(side=TOP, pady=(5,0),  fill=Y)

        #region button

        
        button = Button(
        rbutton_frame, 
            text="دفتر", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12),
            command= book_click,
            width=20)
        button.pack(pady=(30,10), padx=0)

        button = Button(
            rbutton_frame, 
            text="بدهی ها", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= debt_click,
            width=20)
        button.pack(pady=(0,10))

        button = Button(
            rbutton_frame, 
            text='موجودی انبار', 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= storage_click,
            width=20)
        button.pack(pady=(0,10))

        button = Button(
            rbutton_frame, 
            text="تحویل انبار", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= delivery,
            width=20)
        button.pack(pady=(0,10))

        button = Button(
            rbutton_frame, 
            text="کاربر ها", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= users_click,
            width=20)
        button.pack(pady=(0,10))

        button = Button(
            rbutton_frame, 
            text="درآمد و فروش", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= income_click,
            width=20)
        button.pack(pady=(0,10))

       
        #endregion

        #region table

        table['columns'] = ('4','3', '2', '1')

        table.column('#0', width=0, stretch=NO)
        table.column('4', width=150, anchor='center')
        table.column('3', width=150, anchor='center')
        table.column('2', width=150, anchor='center') 
        table.column('1', width=5, anchor='center')

        table.heading('#0', text='', anchor='center') 
        table.heading('2', text='کاربر', anchor='center')
        table.heading('4', text='بدهی', anchor='center')
        table.heading('3', text='نام بیمار', anchor='center')
        table.heading('1', text='#', anchor='center')

        table.pack(padx=(0,10), pady=10, fill=BOTH)
        table.unbind("<Double-1>")


        #endregion


        show_table()
  
    def storage_click():

        def show_table():

            for item in table.get_children():
                table.delete(item)

            DATABASE_DIR = 'database'
            DATABASE_PATH = os.path.join(DATABASE_DIR, 'admin.db')
            connection = sqlite3.connect(DATABASE_PATH)
            cursor = connection.cursor()
            cursor.execute('''
            CREATE TABLE IF NOT EXISTS storage (
                med BLOB NOT NULL,
                poranian INTEGER,
                toroski INTEGER,
                store INTEGER
            )
            ''')
            cursor.execute(f'SELECT * FROM storage')
            rows = cursor.fetchall()

            data=[]


            for row in rows:

                data.append(row)   



            for i, row in enumerate(data):
                med = row[0]
                poranin = row[1]
                toroski = row[2]
                storage = row[3]

                tag = 'oddrow' if i % 2 == 0 else 'evenrow'
                table.insert("", "end", values=(storage, toroski,poranin, med), tags=(tag,))
        

        for widgets in rbutton_frame.winfo_children():
            widgets.destroy()

        for widgets in title_frame.winfo_children():
                widgets.destroy()

        for widgets in main_entry_frame.winfo_children():
            widgets.destroy()

        for widgets in table_frame.winfo_children():
            widgets.destroy()

        #region grid

        scrollbar_y = Scrollbar(master=table_frame, orient="vertical")
        scrollbar_y.pack(side=LEFT, fill=Y, pady=10, padx=(10,0))

        

        style = ttk.Style()
        style.configure("Alt.Treeview", rowheight=48, font=("Dubai", 14))  # فونت داده‌ها
        style.configure("Alt.Treeview.Heading", font=("Dubai", 15)) 
        table = Treeview(table_frame, show="headings", height=100, style="Alt.Treeview")
        


        table.pack(padx=(0,10), pady=10, fill=BOTH)

        scrollbar_y["command"] = table.yview
        table.tag_configure('evenrow', background='#f0f0f0')  # خاکستری روشن
        table.tag_configure('oddrow', background='#d0d0d0') 

        #endregion

        for item in table.get_children():
            table.delete(item)


        #region frame

        button_entry_frame = Frame(master=main_entry_frame, height=30, width=300, bg=color3)
        button_entry_frame.pack(side=LEFT, fill=Y)
        button_entry_frame.propagate(False)

        entry_frame = Frame(master=main_entry_frame, height=30, width=400, bg=color3)
        entry_frame.pack(side=LEFT, fill=Y)
        entry_frame.propagate(False)

        title_entry_frame = Frame(master=entry_frame, height=50, width=200, bg=color3)
        title_entry_frame.pack(side=TOP)
        title_entry_frame.propagate(False)

        box_entry_frame = Frame(master=entry_frame, height=40, width=190, bg=color3)
        box_entry_frame.pack(side=TOP)
        box_entry_frame.propagate(False)

        #endregion

        

        book_label= ttk.Label(
            master=title_frame,
            text="موجودی انبار",
            font=("Dubai", 15, 'bold'),
            compound=TOP,
            background=color3

        )
        book_label.pack(side=TOP, pady=(5,0),  fill=Y)

        #region button

        
        button = Button(
        rbutton_frame, 
            text="دفتر", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12),
            command= book_click,
            width=20)
        button.pack(pady=(30,10), padx=0)

        button = Button(
            rbutton_frame, 
            text="بدهی ها", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= debt_click,
            width=20)
        button.pack(pady=(0,10))

        button = Button(
            rbutton_frame, 
            text='موجودی انبار', 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= storage_click,
            width=20)
        button.pack(pady=(0,10))

        button = Button(
            rbutton_frame, 
            text="تحویل انبار", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= delivery,
            width=20)
        button.pack(pady=(0,10))

        button = Button(
            rbutton_frame, 
            text="کاربر ها", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= users_click,
            width=20)
        button.pack(pady=(0,10))

        button = Button(
            rbutton_frame, 
            text="درآمد و فروش", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= income_click,
            width=20)
        button.pack(pady=(0,10))

       
        #endregion

        #region table

        table['columns'] = ('4','3', '2', '1')

        table.column('#0', width=0, stretch=NO)
        table.column('4', width=150, anchor='center')
        table.column('3', width=150, anchor='center')
        table.column('2', width=150, anchor='center') 
        table.column('1', width=5, anchor='center')

        table.heading('#0', text='', anchor='center') 
        table.heading('2', text='پورانیان', anchor='center')
        table.heading('4', text='انبار اصلی', anchor='center')
        table.heading('3', text='طرسکی/عرب', anchor='center')
        table.heading('1', text='دارو', anchor='center')

        table.pack(padx=(0,10), pady=10, fill=BOTH)
        table.unbind("<Double-1>")


        #endregion


        show_table()
   
    def delivery():

        def show_table():

            for item in table.get_children():
                table.delete(item)

            DATABASE_DIR = 'database'
            DATABASE_PATH = os.path.join(DATABASE_DIR, 'admin.db')
            connection = sqlite3.connect(DATABASE_PATH)
            cursor = connection.cursor()
            cursor.execute('''
            CREATE TABLE IF NOT EXISTS delivery_day (
                user BLOB NOT NULL,
                date INTEGER
            )
            ''')
            cursor.execute(f'SELECT * FROM delivery_day')
            rows = cursor.fetchall()

            data=[]


            for row in rows:

                data.append(row)  

            data_sorted = sorted(
                data,
                key=lambda r: tuple(map(int, r[1].split("-")[::-1])),
                reverse=True
            )

            for i, row in enumerate(data_sorted):
                number = i+1
                name = row[0]
                date = row[1]

                tag = 'oddrow' if i % 2 == 0 else 'evenrow'
                table.insert("", "end", values=(date, name, number), tags=(tag,))

            current_date = jdatetime.datetime.now()

            day_entry.delete(0, END)
            month_entry.delete(0, END)
            year_entry.delete(0, END)

            day_entry.insert(0, current_date.strftime('%d'))
            month_entry.insert(0, current_date.strftime('%m'))
            year_entry.insert(0, current_date.strftime('%Y'))

            name_entry.set('')

        def add_btn():


            reciev_name = name_entry.get()
            reciev_date = (f'{year_entry.get()}-{month_entry.get()}-{day_entry.get()}')
            
            
            CheckAdddDeliveryDay(name = reciev_name , date = reciev_date)

            show_table()

        def remove_btn():

            selected_item = table.selection()

            if selected_item:  
                for item in selected_item:
                    values = table.item(item, 'values')
                    
                    name = values[1]
                    date = values[0]

                CheckDeleteDeliveryDay( name = name , date = date )   
                show_table()   
                    
            else:
                msg.showerror("Error", "!لطفا ردیفی برای حذف کردن انتخاب کنید")


        for widgets in rbutton_frame.winfo_children():
            widgets.destroy()

        for widgets in title_frame.winfo_children():
                widgets.destroy()

        for widgets in main_entry_frame.winfo_children():
            widgets.destroy()

        for widgets in table_frame.winfo_children():
            widgets.destroy()

        #region grid

        scrollbar_y = Scrollbar(master=table_frame, orient="vertical")
        scrollbar_y.pack(side=LEFT, fill=Y, pady=10, padx=(10,0))

        

        style = ttk.Style()
        style.configure("Alt.Treeview", rowheight=48, font=("Dubai", 14))  # فونت داده‌ها
        style.configure("Alt.Treeview.Heading", font=("Dubai", 15)) 
        table = Treeview(table_frame, show="headings", height=100, style="Alt.Treeview")
        


        table.pack(padx=(0,10), pady=10, fill=BOTH)

        scrollbar_y["command"] = table.yview
        table.tag_configure('evenrow', background='#f0f0f0')  # خاکستری روشن
        table.tag_configure('oddrow', background='#d0d0d0') 

        #endregion


        for item in table.get_children():
            table.delete(item)


        #region frame

        button_entry_frame = Frame(master=main_entry_frame, height=30, width=300, bg=color3)
        button_entry_frame.pack(side=LEFT, fill=Y)
        button_entry_frame.propagate(False)

        entry_frame = Frame(master=main_entry_frame, height=30, width=400, bg=color3)
        entry_frame.pack(side=LEFT, fill=Y)
        entry_frame.propagate(False)

        title_entry_frame = Frame(master=entry_frame, height=50, width=400, bg=color3)
        title_entry_frame.pack(side=TOP)
        title_entry_frame.propagate(False)

        box_entry_frame = Frame(master=entry_frame, height=40, width=400, bg=color3)
        box_entry_frame.pack(side=TOP)
        box_entry_frame.propagate(False)

        #endregion

        

        book_label= ttk.Label(
            master=title_frame,
            text="تحویلی",
            font=("Dubai", 15, 'bold'),
            compound=TOP,
            background=color3

        )
        book_label.pack(side=TOP, pady=(5,0),  fill=Y)

        #region button

        button = Button(
        button_entry_frame, 
        text="اضافه", 
        bg=color2, 
        fg="#82E171", 
        font=("Dubai", 12, 'bold'),
        command= add_btn,
        width=10
        )
        button.pack(side=RIGHT,pady=6, padx=(0,0))

        button = Button(
        button_entry_frame, 
        text="حذف", 
        bg=color2, 
        fg="#EE4E4E", 
        font=("Dubai", 12, 'bold'),
        command= remove_btn,
        width=10
        )
        button.pack(side=RIGHT,pady=5, padx=10)

        
        button = Button(
        rbutton_frame, 
            text="دفتر", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12),
            command= book_click,
            width=20)
        button.pack(pady=(30,10), padx=0)

        button = Button(
            rbutton_frame, 
            text="بدهی ها", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= debt_click,
            width=20)
        button.pack(pady=(0,10))

        button = Button(
            rbutton_frame, 
            text='موجودی انبار', 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= storage_click,
            width=20)
        button.pack(pady=(0,10))

        button = Button(
            rbutton_frame, 
            text="تحویل انبار", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= delivery,
            width=20)
        button.pack(pady=(0,10))

        button = Button(
            rbutton_frame, 
            text="کاربر ها", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= users_click,
            width=20)
        button.pack(pady=(0,10))

        button = Button(
            rbutton_frame, 
            text="درآمد و فروش", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= income_click,
            width=20)
        button.pack(pady=(0,10))

       
        #endregion

        #region table

        table['columns'] = ('3', '2', '1')

        table.column('#0', width=0, stretch=NO)
        table.column('3', width=150, anchor='center')
        table.column('2', width=150, anchor='center') 
        table.column('1', width=5, anchor='center')

        table.heading('#0', text='', anchor='center') 
        table.heading('3', text='تاریخ', anchor='center')
        table.heading('2', text='کاربر', anchor='center')
        table.heading('1', text='#', anchor='center')

        table.pack(padx=(0,10), pady=10, fill=BOTH)
        table.bind("<Double-1>", lambda e, t=table: click_open_delivery(e, t))

        #endregion

        #region entry

        date_label= ttk.Label(
            master=title_entry_frame,
            text='کاربر',
            font=("Dubai", 12),
            compound=TOP,
            background=color3

        )
        date_label.pack(side=RIGHT, pady=(5,0),  fill=Y, padx=(0,40))


        date_label= ttk.Label(
            master=title_entry_frame,
            text="تاریخ",
            font=("Dubai", 12),
            compound=TOP,
            background=color3

        )
        date_label.pack(side=RIGHT, pady=(5,0),  fill=Y, padx=(0,100))


        name_entry= StringVar(value="")
        options = ["طرسکی/عرب", "پورانیان",'انبار اصلی']
        combo = Combobox(
            box_entry_frame, 
            values=options, 
            state="readonly", 
            justify='center',
            style="Centered.TCombobox",
            textvariable=name_entry,
            font=("Dubai", 12),
            width=10
            ) 
        combo.current(0)  
        combo.pack( side=RIGHT, padx=2)

        day_entry=Entry(
            master=box_entry_frame,
            justify='center',
            width=4,
            font=("Dubai", 12),
        )
        day_entry.pack(fill=BOTH, expand=False, side=RIGHT, padx=(0,10))
        day = 'روز'
        day_entry.insert(0, day)

        month_entry=Entry(
            master=box_entry_frame,
            justify='center',
            width=4,
            font=("Dubai", 12),
        )
        month_entry.pack(fill=BOTH, expand=False, side=RIGHT)
        month = 'ماه'
        month_entry.insert(0, month)

        year_entry=Entry(
            master=box_entry_frame,
            justify='center',
            width=6,
            font=("Dubai", 12),
        )
        year_entry.pack(fill=BOTH, expand=False, side=RIGHT)
        year = 'سال'
        year_entry.insert(0, year)

        #endregion
        show_table()

    def click_open_delivery(event, table):


        
        selected_item = table.focus()

        item_values = table.item(selected_item, 'values')

        id_name = item_values[1]

        id_date = item_values[0]

        id_title= f'{item_values[1]}-{item_values[0]}'

        def show_table():

            for item in table.get_children():
                table.delete(item)

            DATABASE_DIR = 'database'
            DATABASE_PATH = os.path.join(DATABASE_DIR, 'admin.db')
            connection = sqlite3.connect(DATABASE_PATH)
            cursor = connection.cursor()
            cursor.execute(f'''
            CREATE TABLE IF NOT EXISTS '{id_title}' (
                med BLOB NOT NULL,  
                amount INTEGER
            )
            ''')
            cursor.execute(f'SELECT * FROM "{id_title}"')
            rows = cursor.fetchall()
            
            connection.close()

            data=[]


            for row in rows:

                data.append(row)  

            for i, row in enumerate(data):
                number = i+1
                med = row[0]
                amount = row[1]

                tag = 'oddrow' if i % 2 == 0 else 'evenrow'
                table.insert("", "end", values=(amount, med, number), tags=(tag,))
        

            amount_entry.delete(0,END)
            sel_val.set('')


        def add_btn():

            

            
            reciev_title = id_title

            reciev_name = id_name

            if reciev_name == 'پورانیان':
                reciev_name = 'poranian'
            if reciev_name == 'طرسکی/عرب':
                reciev_name = 'toroski'
            if reciev_name == 'انبار اصلی':
                reciev_name = 'store'


            reciev_med = sel_val.get()
            receiv_amount = amount_var.get()
            

            CheckAddDelivery(title = reciev_title, name = reciev_name , med = reciev_med, amount= receiv_amount)
            show_table()

        def remove_btn():

            selected_item = table.selection()

            if selected_item:  
                for item in selected_item:

                    reciev_title = id_title
                    reciev_name = id_name

                    if reciev_name == 'پورانیان':
                        reciev_name = 'poranian'
                    if reciev_name == 'طرسکی/عرب':
                        reciev_name = 'toroski'
                    if reciev_name == 'انبار اصلی':
                        reciev_name = 'store'


                    values = table.item(item, 'values')
                    med = values[1]
                    amount = values[0]

                CheckDeleteDelivery(title = reciev_title, name = reciev_name , med = med, amount= amount)   
                show_table()   
                    
            else:
                msg.showerror("Error", "!لطفا ردیفی برای حذف کردن انتخاب کنید")

        


        for widgets in title_frame.winfo_children():
                widgets.destroy()

        for widgets in main_entry_frame.winfo_children():
            widgets.destroy()

        for widgets in table_frame.winfo_children():
            widgets.destroy()

        #region grid

        scrollbar_y = Scrollbar(master=table_frame, orient="vertical")
        scrollbar_y.pack(side=LEFT, fill=Y, pady=10, padx=(10,0))

        

        style = ttk.Style()
        style.configure("Alt.Treeview", rowheight=48, font=("Dubai", 14))  # فونت داده‌ها
        style.configure("Alt.Treeview.Heading", font=("Dubai", 15)) 
        table = Treeview(table_frame, show="headings", height=100, style="Alt.Treeview")
        


        table.pack(padx=(0,10), pady=10, fill=BOTH)

        scrollbar_y["command"] = table.yview
        table.tag_configure('evenrow', background='#f0f0f0')  # خاکستری روشن
        table.tag_configure('oddrow', background='#d0d0d0') 

        #endregion

        for item in table.get_children():
            table.delete(item)

        title1_frame = Frame(master=title_frame, height=50, width=140, bg=color3)
        title1_frame.pack(side=RIGHT, fill=Y)
        title1_frame.propagate(False)

        title_label= ttk.Label(
            master=title1_frame,
            text=id_name,
            font=("Dubai", 14, 'bold'),
            compound=TOP,
            background=color3

        )
        title_label.pack(side=LEFT, pady=(5,0),  fill=Y)

        title2_frame = Frame(master=title_frame, height=50, width=210, bg=color3)
        title2_frame.pack(side=RIGHT, fill=Y, padx=(10,0))
        title2_frame.propagate(False)


        title_label= ttk.Label(
            master=title2_frame,
            text=id_date,
            font=("Dubai", 14, 'bold'),
            compound=TOP,
            background=color3

        )
        title_label.pack(side=RIGHT, pady=(5,0),  fill=Y, padx=(0,10))

        


        #region frame


        button_entry_frame = Frame(master=main_entry_frame, height=30, width=400, bg=color3)
        button_entry_frame.pack(side=LEFT, fill=Y)
        button_entry_frame.propagate(False)

        entry_frame = Frame(master=main_entry_frame, height=30, width=450, bg=color3)
        entry_frame.pack(side=LEFT, fill=Y)
        entry_frame.propagate(False)


        title_entry_frame = Frame(master=entry_frame, height=50, width=200, bg=color3)
        title_entry_frame.pack(side=TOP, fill=X)
        title_entry_frame.propagate(False)

        box_entry_frame = Frame(master=entry_frame, height=40, width=190, bg=color3)
        box_entry_frame.pack(side=TOP, fill=X)
        box_entry_frame.propagate(False)

        #endregion

        #region button  


        button = Button(
            button_entry_frame, 
            text="اضافه", 
            bg=color2, 
            fg="#82E171", 
            font=("Dubai", 12, 'bold'),
            command= add_btn,
            width=10
        )
        button.pack(side=RIGHT,pady=6, padx=(0,0))

        button = Button(
            button_entry_frame, 
            text="حذف", 
            bg=color2, 
            fg="#EE4E4E", 
            font=("Dubai", 12, 'bold'),
            command= remove_btn,
            width=10
        )
        button.pack(side=RIGHT,pady=5, padx=10)

        button = Button(
            rbutton_frame, 
            text="بازگشت", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12),
            command= delivery,
            width=10
        )
        button.pack(pady=50, padx=0)

  

     #endregion

        #region table

        table['columns'] = ('3', '2', '1')

        table.column('#0', width=0, stretch=NO)
        table.column('3', width=150, anchor='center')
        table.column('2', width=150, anchor='center') 
        table.column('1', width=5, anchor='center')

        table.heading('#0', text='', anchor='center') 
        table.heading('3', text='تعداد', anchor='center')
        table.heading('2', text='دارو', anchor='center')
        table.heading('1', text='#', anchor='center')

        #endregion

        #region entry


       

        med_label= ttk.Label(
            master=title_entry_frame,
            text='دارو',
            font=("Dubai", 12),
            compound=TOP,
            background=color3

        )
        med_label.pack(side=RIGHT, pady=(5,0),   padx=(0,200))

        amount_label= ttk.Label(
            master=title_entry_frame,
            text='تعداد',
            font=("Dubai", 12),
            compound=TOP,
            background=color3

        )
        amount_label.pack(side=RIGHT, pady=(5,0),  padx=(0,100))


    
        sel_val= StringVar(value="")
        options = ['متادون5','متادون20',"متادون40","شربت متادون",  'B2',  'B0.4',"اپیوم" ]
        combo = Combobox(
            box_entry_frame, 
            values=options, 
            state="readonly", 
            justify='center',
            style="Centered.TCombobox",
            textvariable=sel_val,
            font=("Dubai", 12),
            width=12
            ) 
        combo.current(0)  
        combo.pack( side=RIGHT, padx=(2,150), pady=(0,10))

        amount_var = StringVar()
        amount_entry=Entry(
            master=box_entry_frame,
            textvariable=amount_var,
            justify='center',
            width=12,
            font=("Dubai", 12),
        )
        amount_entry.pack(fill=X, expand=False, side=RIGHT, padx=(0,5), pady=(0,10))

        #endregion

        show_table()
       
    def users_click():

        def show_table():

            for item in table.get_children():
                table.delete(item)

            DATABASE_DIR = 'database'
            DATABASE_PATH = os.path.join(DATABASE_DIR, f'{database}.db')
            connection = sqlite3.connect(DATABASE_PATH)
            cursor = connection.cursor()
            cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                username BLOB NOT NULL,
                password BLOB NOT NULL
            )
            ''')
            cursor.execute(f'SELECT * FROM users')
            rows = cursor.fetchall()

            data=[]


            for row in rows:
                data.append(row)   


            for i, row in enumerate(data):
                number = i+1
                user = row[0]
                password = row[1]

                tag = 'oddrow' if i % 2 == 0 else 'evenrow'
                table.insert("", "end", values=( password,user, number), tags=(tag,))
        

        def edit_btn():

            selected_item = table.selection()

            if selected_item:  

                for item in selected_item:
                    values = table.item(item, 'values')
                    
                    user = values[1]

                def edit_in_btn():

                    password = password_entry.get()
                    result = CheckEditUser(password = password ,user = user, database= database)
                    if result:
                        form.quit()
                        form.destroy()
                        show_table()


                form = Tk()
                form.title(f"Edit {user}")

                form_width = 400
                form_height = 140
                left_pad = (form.winfo_screenwidth()//2) - (form_width//2) - 150
                top_pad = (form.winfo_screenheight()//2) - (form_height//2) - 60
                form.geometry(f"{form_width}x{form_height}+{left_pad}+{top_pad}")
                form.configure(bg=color1)
                form.overrideredirect(False)
                style = ttk.Style()
                style.configure("Table.TFrame", background=color1)


                #region frame
                button_entry_frame = Frame(master=form, height=100, width=140, bg=color1)
                button_entry_frame.pack(side=LEFT)
                button_entry_frame.propagate(False)


                entry_frame = Frame(master=form, height=100, width=200, bg=color1)
                entry_frame.pack(side=LEFT)
                entry_frame.propagate(False)

                title_entry_frame = Frame(master=entry_frame, height=50, width=200, bg=color1)
                title_entry_frame.pack(side=TOP)
                title_entry_frame.propagate(False)

                box_entry_frame = Frame(master=entry_frame, height=40, width=300, bg=color1)
                box_entry_frame.pack(side=TOP)
                box_entry_frame.propagate(False)
                #endregion

                #region entry

                date_label= ttk.Label(
                master=title_entry_frame,
                text='New Password',
                font=("Dubai", 12, 'bold'),
                compound=TOP,
                background=color1

                )
                date_label.pack(side=TOP, pady=(5,0),  fill=Y, padx=(0,50))

                password_entry=Entry(
                master=box_entry_frame,
                justify='center',
                width=30
                )
                password_entry.pack(fill=BOTH, expand=False, side=RIGHT, padx=(0,50))




                button = Button(
                button_entry_frame, 
                text="ویرایش", 
                bg=color2, 
                fg="#DAE459", 
                font=("Dubai", 10, 'bold'),
                command= edit_in_btn,
                width=10
                )
                button.pack(side = RIGHT, pady=(40,0), padx=(0,10))

                #endregion



                form.mainloop() 
                    
            else:
                msg.showerror("Error", "!لطفا ردیفی برای ویرایش کردن انتخاب کنید")


        for widgets in rbutton_frame.winfo_children():
            widgets.destroy()

        for widgets in title_frame.winfo_children():
                widgets.destroy()

        for widgets in main_entry_frame.winfo_children():
            widgets.destroy()

        for widgets in table_frame.winfo_children():
            widgets.destroy()

        #region grid

        scrollbar_y = Scrollbar(master=table_frame, orient="vertical")
        scrollbar_y.pack(side=LEFT, fill=Y, pady=10, padx=(10,0))

        

        style = ttk.Style()
        style.configure("Alt.Treeview", rowheight=48, font=("Dubai", 14))  # فونت داده‌ها
        style.configure("Alt.Treeview.Heading", font=("Dubai", 15)) 
        table = Treeview(table_frame, show="headings", height=100, style="Alt.Treeview")
        


        table.pack(padx=(0,10), pady=10, fill=BOTH)

        scrollbar_y["command"] = table.yview
        table.tag_configure('evenrow', background='#f0f0f0')  # خاکستری روشن
        table.tag_configure('oddrow', background='#d0d0d0') 

        #endregion

        for item in table.get_children():
            table.delete(item)



        

        book_label= ttk.Label(
            master=title_frame,
            text='کاربر ها',
            font=("Dubai", 15, 'bold'),
            compound=TOP,
            background=color3

        )
        book_label.pack(side=TOP, pady=(5,0),  fill=Y)

        #region button

        button = Button(
            main_entry_frame, 
            text="ویرایش", 
            bg=color2, 
            fg="#DAE459", 
            font=("Dubai", 12, 'bold'),
            command= edit_btn,
            width=30
        )
        button.pack(side = TOP, pady=(40,0))

        
        button = Button(
            rbutton_frame, 
            text="دفتر", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12),
            command= book_click,
            width=20)
        button.pack(pady=(30,10), padx=0)

        button = Button(
            rbutton_frame, 
            text="بدهی ها", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= debt_click,
            width=20)
        button.pack(pady=(0,10))

        button = Button(
            rbutton_frame, 
            text='موجودی انبار', 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= storage_click,
            width=20)
        button.pack(pady=(0,10))

        button = Button(
            rbutton_frame, 
            text="تحویل انبار", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= delivery,
            width=20)
        button.pack(pady=(0,10))

        button = Button(
            rbutton_frame, 
            text="کاربر ها", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= users_click,
            width=20)
        button.pack(pady=(0,10))

        button = Button(
            rbutton_frame, 
            text="درآمد و فروش", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= income_click,
            width=20)
        button.pack(pady=(0,10))

       
        #endregion

        #region table

        table['columns'] = ('3', '2', '1')

        table.column('#0', width=0, stretch=NO)
        table.column('3', width=150, anchor='center')
        table.column('2', width=150, anchor='center') 
        table.column('1', width=5, anchor='center')

        table.heading('#0', text='', anchor='center') 
        table.heading('2', text='کاربر ها', anchor='center')
        table.heading('3', text='رمز', anchor='center')
        table.heading('1', text='#', anchor='center')

        table.pack(padx=(0,10), pady=10, fill=BOTH)
        table.unbind("<Double-1>")


        #endregion


        show_table()

    def income_click():

        for widgets in title_frame.winfo_children():
            widgets.destroy()

        for widgets in main_entry_frame.winfo_children():
            widgets.destroy()

        
        for widgets in table_frame.winfo_children():
            widgets.destroy()

        book_label= ttk.Label(
            master=title_frame,
            text='درآمد و فروش',
            font=("Dubai", 15, 'bold'),
            compound=TOP,
            background=color3

        )
        book_label.pack(side=TOP, pady=(5,0),  fill=Y)

        title_val= StringVar(value="")
        options = ['درآمد', 'دارو']
        title_comb = Combobox(
            main_entry_frame, 
            values=options, 
            state="readonly", 
            justify='center',
            style="Centered.TCombobox",
            textvariable=title_val,
            font=("Dubai", 12),
            width=10
            ) 
        title_comb.current(0)  
        title_comb.pack( side=RIGHT, padx=(0,200))


        sort_val= StringVar(value="")
        options = ['ماه', 'سال']
        sort_comb = Combobox(
            main_entry_frame, 
            values=options, 
            state="readonly", 
            justify='center',
            style="Centered.TCombobox",
            textvariable=sort_val,
            font=("Dubai", 12),
            width=10
            ) 
        sort_comb.current(0)  
        sort_comb.pack( side=RIGHT, padx=8)

        med_val= StringVar(value="")
        options = ["اپیوم", "شربت متادون", "متادون40",'متادون20','B2', 'متادون5', 'B0.4', 'تشکیل پرونده','تسویه', "ظرف"]
        med_comb = Combobox(
            main_entry_frame, 
            values=options, 
            state="readonly", 
            justify='center',
            style="Centered.TCombobox",
            textvariable=med_val,
            font=("Dubai", 12),
            width=10
            ) 
        med_comb.current(0)  
        title_val.set('')
        sort_val.set('')
        med_val.set('')

        def on_pick(event=None):
            if title_val.get() != '' and sort_val.get()!= '':
                if title_val.get() == 'درآمد':

                    #region mathing money
                    data1=[]

                    DATABASE_DIR = 'database'
                    DATABASE_PATH = os.path.join(DATABASE_DIR, 'poranian.db')
                    connection = sqlite3.connect(DATABASE_PATH)
                    cursor = connection.cursor()
                    cursor.execute('''
                    CREATE TABLE IF NOT EXISTS day (
                        date BLOB NOT NULL,
                        cash INTEGER,
                        pose INTEGER
                    )
                    ''')
                    cursor.execute("""
                        SELECT date, cash, pose
                        FROM day
                        ORDER BY CAST(date AS TEXT) ASC;   
                    """)
                    rows = cursor.fetchall()
                    cursor.close()

                    for row in rows:
                        
                        data1.append(row)  

                    new_data1 = defaultdict(int) 

                    for r in data1:
                        if len(r) < 3:
                            raise ValueError(f"Row too short: {r}")
                        
                        date, cash, pos = r[0], r[1], r[2]
                        cash = int(str(cash).replace(",", "").strip())
                        

                        pos = int(str(pos).replace(",", "").strip())

                        total = cash + pos
                        new_data1[date] += total

                    data1 = [[date, amount] for date, amount in sorted(new_data1.items())]

                    data2=[]

                    DATABASE_DIR = 'database'
                    DATABASE_PATH = os.path.join(DATABASE_DIR, 'toroski.db')
                    connection = sqlite3.connect(DATABASE_PATH)
                    cursor = connection.cursor()
                    cursor.execute('''
                    CREATE TABLE IF NOT EXISTS day (
                        date BLOB NOT NULL,
                        cash INTEGER,
                        pose INTEGER
                    )
                    ''')
                    cursor.execute("""
                        SELECT date, cash, pose
                        FROM day
                        ORDER BY CAST(date AS TEXT) ASC;   
                    """)
                    rows = cursor.fetchall()
                    cursor.close()


                    for row in rows:
                        data2.append(row)  

                    new_data2 = defaultdict(int) 

                    for r in data2:
                        if len(r) < 3:
                            raise ValueError(f"Row too short: {r}")
                        
                        date, cash, pos = r[0], r[1], r[2]
                        cash = int(str(cash).replace(",", "").strip())
                        

                        pos = int(str(pos).replace(",", "").strip())

                        total = cash + pos
                        new_data2[date] += total

                    data2 = [[date, amount] for date, amount in sorted(new_data2.items())]

                    def merge_sum(a, b):
                        s = defaultdict(int)
                        for d, x in a + b:
                            s[d] += int(str(x).replace(",", ""))  
                        return [[d, v] for d, v in sorted(s.items())] 
                    

                    data = merge_sum(data1, data2)

                    #endregion

                    if sort_val.get() == 'ماه':
                    
                        btn_prev.pack(side="right", padx=(4,50))
                        title_lbl.pack(side="right", padx=8) 
                        btn_next.pack(side="right", padx=4)
                        

                        def norm_jalali(s: str) -> str:
                            s = str(s).strip().replace("/", "-")
                            y, m, d = s.split("-")
                            return f"{int(y):04d}-{int(m):02d}-{int(d):02d}"

                        def jstr_to_greg_dt(jstr: str) -> datetime:
                            y, m, d = map(int, norm_jalali(jstr).split("-"))
                            g = jdatetime.date(y, m, d).togregorian()
                            return datetime(g.year, g.month, g.day)

                        def format_tick_day_jalali(x, pos=None):
                            
                            dt = mdates.num2date(x).replace(tzinfo=None)
                            j = jdatetime.date.fromgregorian(date=dt.date())
                            return f"{j.day:02d}"

                        def month_key(jstr: str) -> str:
                            return norm_jalali(jstr)[:7]  

                        data = [[norm_jalali(d), int(v)] for d, v in data]
                        data.sort(key=lambda x: x[0])
                        months = sorted({month_key(d) for d, _ in data})
                        idx = 0  

                        
                        def rows_of(month: str):
                            return [row for row in data if row[0].startswith(month)]

                        def draw(month: str):
                            rows = rows_of(month)
                            ax.clear()

                            dates = [jstr_to_greg_dt(d) for d, _ in rows]
                            values = [v for _, v in rows]

                            ax.plot(dates, values, marker="o", linewidth=2)
                            ax.set_title(f"{month}", pad=12)
                            ax.set_xlabel("")               
                            ax.set_ylabel("")

                            ax.xaxis.set_major_locator(mdates.DayLocator(interval=1))
                            ax.xaxis.set_major_formatter(FuncFormatter(format_tick_day_jalali))

                            ax.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))

                            ax.grid(True, linestyle="--", alpha=0.35)
                            fig.tight_layout()
                            canvas.draw_idle()

                            total = sum(values)
                            title_lbl.config(text=f"{month} | جمع: {total:,.0f} تومان")

                        def go_prev():
                            nonlocal  idx
                            idx = (idx - 1) % len(months)
                            draw(months[idx])

                        def go_next():
                            nonlocal  idx
                            idx = (idx + 1) % len(months)
                            draw(months[idx])

                        btn_prev.config(command=go_prev)
                        btn_next.config(command=go_next)

                        form.bind("<Left>", lambda e: go_prev())
                        form.bind("<Right>", lambda e: go_next())

                        draw(months[idx])



                    if sort_val.get() == 'سال':


                        def monthly_sum_yyyy_mm(data):
                            s = defaultdict(int)
                            for d, amount in data:          # d = 'YYYY-MM-DD'
                                d = str(d).replace("/", "-").strip()
                                y, m, _ = d.split("-")
                                val = int(str(amount).replace(",", "").replace("٬", "").strip())
                                s[(int(y), int(m))] += val

                            # خروجی: [['YYYY-MM', total], ...] به ترتیب زمانی
                            return [[f"{y:04d}-{m:02d}", total] for (y, m), total in sorted(s.items())]
                        
                        data2 = monthly_sum_yyyy_mm(data)
                        btn_prev.pack_forget()
                        btn_next.pack_forget()
                        title_lbl.pack_forget()
                        ax.clear()

                        rows = [(str(m).strip(), int(v)) for m, v in data2]
                        rows.sort(key=lambda x: x[0])

                        labels = [m for m, _ in rows]
                        values = [v for _, v in rows]
                        x = list(range(len(rows)))  # محور X: اندیس‌ها، برچسب‌ها = YYYY-MM
                        years = sorted({lbl.split("-")[0] for lbl in labels})
                        year_title = years[0] if len(years) == 1 else f"{years[0]}–{years[-1]}"

                        ax.plot(x, values, marker="o", linewidth=2)
                        ax.set_title(year_title, pad=12)
                        ax.set_xlabel("")
                        ax.set_ylabel("")

                        # برچسب‌های محور X همان YYYY-MM
                        ax.set_xticks(x)
                        ax.set_xticklabels(labels)

                        # جداکننده‌ی هزارگان
                        ax.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))

                        ax.grid(True, linestyle="--", alpha=0.35)
                        fig.tight_layout()
                        canvas.draw_idle()

                    #endregion

            if title_val.get() == 'دارو':
                

                if med_val.get() != '' and sort_val.get()!= '':

                    #region med mathing
                    
                    med = str(med_val.get().replace(' ', '_').strip())

                    DATABASE_DIR = 'database'
                    DATABASE_PATH = os.path.join(DATABASE_DIR, 'admin.db')
                    connection = sqlite3.connect(DATABASE_PATH)
                    cursor = connection.cursor()
                    cursor.execute(f'''
                    CREATE TABLE IF NOT EXISTS "{med}" (
                        date BLOB NOT NULL,
                        amount INTEGER
                    )
                    ''')
                    cursor.execute(f"""
                        SELECT date, amount
                        FROM "{med}"
                        ORDER BY CAST(date AS TEXT) ASC;   
                    """)
                    rows = cursor.fetchall()

                    cursor.execute(f"""
                        SELECT date, money
                        FROM "{med}"
                        ORDER BY CAST(date AS TEXT) ASC;   
                    """)
                    money = cursor.fetchall()
                    cursor.close()

                    data_med = []
                    
                    for row in rows:
                        
                        data_med.append(row)  



                    

                    #endregion


                    if sort_val.get() == 'ماه':
                    
                        btn_prev.pack(side="right", padx=(4,50))
                        title_lbl.pack(side="right", padx=8) 
                        btn_next.pack(side="right", padx=4)
                        

                        def norm_jalali(s: str) -> str:
                            s = str(s).strip().replace("/", "-")
                            y, m, d = s.split("-")
                            return f"{int(y):04d}-{int(m):02d}-{int(d):02d}"

                        def jstr_to_greg_dt(jstr: str) -> datetime:
                            y, m, d = map(int, norm_jalali(jstr).split("-"))
                            g = jdatetime.date(y, m, d).togregorian()
                            return datetime(g.year, g.month, g.day)

                        def format_tick_day_jalali(x, pos=None):
                            
                            dt = mdates.num2date(x).replace(tzinfo=None)
                            j = jdatetime.date.fromgregorian(date=dt.date())
                            return f"{j.day:02d}"

                        def month_key(jstr: str) -> str:
                            return norm_jalali(jstr)[:7]  

                        data_med = [[norm_jalali(d), int(v)] for d, v in data_med]
                        
                        data_med.sort(key=lambda x: x[0])
                        months = sorted({month_key(d) for d, _ in data_med})
                        idx = 0  

                        money_total = money

                        # مثال: money_total = [['1404-05-06', '26,500,000'], ['1404-06-06', '26,500,000'], ...]
                        _PERSIAN_DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")

                        def to_int_amount(x):
                            s = str(x).translate(_PERSIAN_DIGITS).replace(",", "").replace("٬", "").strip()
                            return int(s) if s else 0

                        # جمع مبلغ به ازای هر ماه (کل روزهای آن ماه)
                        money_month_sum = defaultdict(int)
                        for d, amt in money_total:
                            mkey = norm_jalali(d)[:7]   # 'YYYY-MM'
                            money_month_sum[mkey] += to_int_amount(amt)


                        
                        def rows_of(month: str):
                            return [row for row in data_med if row[0].startswith(month)]

                        def draw(month: str):
                            rows = rows_of(month)
                            ax.clear()

                            dates = [jstr_to_greg_dt(d) for d, _ in rows]
                            values = [v for _, v in rows]

                            ax.plot(dates, values, marker="o", linewidth=2)
                            ax.set_title(f"{month}", pad=12)
                            ax.set_xlabel("")
                            ax.set_ylabel("")

                            ax.xaxis.set_major_locator(mdates.DayLocator(interval=1))
                            ax.xaxis.set_major_formatter(FuncFormatter(format_tick_day_jalali))
                            ax.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))

                            ax.grid(True, linestyle="--", alpha=0.35)
                            fig.tight_layout()
                            canvas.draw_idle()

                            total_qty = sum(values)                       # تعداد (جمع ستون values)
                            total_money = money_month_sum.get(month, 0)   # مبلغ همان ماه از money_total
                            title_lbl.config(
                                text=f"{month} | {med_val.get()} \n تعداد: {total_qty:,.0f}\n"
                                    f"مبلغ: {total_money:,.0f} تومان"
                            )


                        def go_prev():
                            nonlocal idx
                            idx = (idx - 1) % len(months)
                            draw(months[idx])

                        def go_next():
                            nonlocal idx
                            idx = (idx + 1) % len(months)
                            draw(months[idx])

                        btn_prev.config(command=go_prev)
                        btn_next.config(command=go_next)
                        form.bind("<Left>",  lambda e: go_prev())
                        form.bind("<Right>", lambda e: go_next())

                        draw(months[idx])




                    if sort_val.get() == 'سال':

                        btn_prev.pack_forget()
                        btn_next.pack_forget()
                        title_lbl.pack_forget()


                        def monthly_sum_yyyy_mm(data):
                            s = defaultdict(int)
                            for d, amount in data:          # d = 'YYYY-MM-DD'
                                d = str(d).replace("/", "-").strip()
                                y, m, _ = d.split("-")
                                val = int(str(amount).replace(",", "").replace("٬", "").strip())
                                s[(int(y), int(m))] += val

                            # خروجی: [['YYYY-MM', total], ...] به ترتیب زمانی
                            return [[f"{y:04d}-{m:02d}", total] for (y, m), total in sorted(s.items())]
                        
                        data2_med = monthly_sum_yyyy_mm(data_med)
                        btn_prev.pack_forget()
                        btn_next.pack_forget()
                        title_lbl.pack_forget()
                        ax.clear()

                        rows = [(str(m).strip(), int(v)) for m, v in data2_med]
                        rows.sort(key=lambda x: x[0])

                        labels = [m for m, _ in rows]
                        values = [v for _, v in rows]
                        x = list(range(len(rows)))  # محور X: اندیس‌ها، برچسب‌ها = YYYY-MM
                        years = sorted({lbl.split("-")[0] for lbl in labels})
                        year_title = years[0] if len(years) == 1 else f"{years[0]}–{years[-1]}"

                        ax.plot(x, values, marker="o", linewidth=2)
                        ax.set_title(year_title, pad=12)
                        ax.set_xlabel("")
                        ax.set_ylabel("")

                        # برچسب‌های محور X همان YYYY-MM
                        ax.set_xticks(x)
                        ax.set_xticklabels(labels)

                        # جداکننده‌ی هزارگان
                        ax.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))

                        ax.grid(True, linestyle="--", alpha=0.35)
                        fig.tight_layout()
                        canvas.draw_idle()

        def on_pick_med(event=None):
            sort_val.set('')

        def on_pick_title(event=None):
            sort_val.set('')

            if title_val.get() == 'درآمد':

                btn_prev.pack_forget()
                btn_next.pack_forget()
                title_lbl.pack_forget()

                med_comb.pack_forget()

            elif title_val.get() == 'دارو':
                sort_comb.pack_forget()
                btn_prev.pack_forget()
                btn_next.pack_forget()
                title_lbl.pack_forget()
                med_comb.pack( side=RIGHT, padx=8)
                sort_comb.pack( side=RIGHT, padx=8)
                
        #region med mathing


        #endregion
                

        title_comb.bind("<<ComboboxSelected>>", on_pick_title)
        sort_comb.bind("<<ComboboxSelected>>", on_pick)
        med_comb.bind("<<ComboboxSelected>>", on_pick_med)



        btn_prev = Button(main_entry_frame, text="▶", background=color1, width=6)

        title_lbl = ttk.Label(
            master=main_entry_frame,
            text="",
            font=("Dubai", 12),
            compound=TOP,
            justify='center',
            background=color1)

        btn_next = Button(main_entry_frame, text="◀",background=color1, width=6)

        class SaveOnlyToolbar(NavigationToolbar2Tk):

            toolitems = [("Save", "Save the figure", "filesave", "save_figure")]

        fig = Figure(figsize=(7.8, 4.7), dpi=100)
        ax = fig.add_subplot(111)
        canvas = FigureCanvasTkAgg(fig, master=table_frame)
        canvas.get_tk_widget().pack(fill= X, expand=False)
        toolbar = SaveOnlyToolbar(canvas, table_frame, pack_toolbar=False)
        toolbar.update()
        toolbar.configure(height=100)
        toolbar.pack_propagate(False) 
        toolbar.pack(fill=X, expand=False)


        


        #endregion


    form = Tk()
    form.title("SepidehS3")

    form_width = 1500
    form_height = 700
    left_pad = (form.winfo_screenwidth()//2) - (form_width//2) - 5
    top_pad = (form.winfo_screenheight()//2) - (form_height//2) - 20
    form.geometry(f"{form_width}x{form_height}+{left_pad}+{top_pad}")
    form.configure(bg=color1)
    form.overrideredirect(False)
    style = ttk.Style()
    style.configure("Table.TFrame", background=color1)

    # region frame

    right_frame = Frame(master=form, height=650, width=300, bg=color2)
    right_frame.pack(side=RIGHT, padx=(10, 25), pady=(25, 25))
    right_frame.propagate(False)

    title_frame = Frame(master=right_frame, height=50, width=420, bg=color3)
    title_frame.pack(side=TOP, padx=(10, 10), pady=(10, 0))
    title_frame.propagate(False)

    rbutton_frame = Frame(master=right_frame, height=600, width=420, bg=color3)
    rbutton_frame.pack(side=TOP, padx=(10, 10), pady=(10, 10))
    rbutton_frame.propagate(False)


    left_frame = Frame(master=form, height=650, width=1300, bg=color2)
    left_frame.pack(side=LEFT, padx=(25, 25), pady=(25, 25))
    left_frame.propagate(False)

    table_frame = Frame(master=left_frame, height=500, width=1200, bg=color3)
    table_frame.pack(side=TOP, padx=(10, 10), pady=(10, 10))
    table_frame.propagate(False)

    main_entry_frame = Frame(master=left_frame, height=200, width=1200, bg=color3)
    main_entry_frame.pack(side=TOP, padx=(10, 10), pady=(0, 10))
    main_entry_frame.propagate(False)

    #endregion
 
    #region button

    button = Button(
        rbutton_frame, 
        text="دفتر", 
        bg=color2, 
        fg="white", 
        font=("Dubai", 12),
        command= book_click,
        width=20)
    button.pack(pady=(30,10), padx=0)

    button = Button(
        rbutton_frame, 
        text="بدهی ها", 
        bg=color2, 
        fg="white", 
        font=("Dubai", 12), 
        command= debt_click,
        width=20)
    button.pack(pady=(0,10))

    button = Button(
        rbutton_frame, 
        text='موجودی انبار', 
        bg=color2, 
        fg="white", 
        font=("Dubai", 12), 
        command= storage_click,
        width=20)
    button.pack(pady=(0,10))

    button = Button(
        rbutton_frame, 
        text="تحویل انبار", 
        bg=color2, 
        fg="white", 
        font=("Dubai", 12), 
        command= delivery,
        width=20)
    button.pack(pady=(0,10))

    button = Button(
        rbutton_frame, 
        text="کاربر ها", 
        bg=color2, 
        fg="white", 
        font=("Dubai", 12), 
        command= users_click,
        width=20)
    button.pack(pady=(0,10))

    button = Button(
        rbutton_frame, 
        text="درآمد و فروش", 
        bg=color2, 
        fg="white", 
        font=("Dubai", 12), 
        command= income_click,
        width=20)
    button.pack(pady=(0,10))

    #endregion

    

    #region grid

    scrollbar_y = Scrollbar(master=table_frame, orient="vertical")
    scrollbar_y.pack(side=LEFT, fill=Y, pady=10, padx=(10,0))

    

    style = ttk.Style()
    style.configure("Alt.Treeview", rowheight=48, font=("Dubai", 14))  # فونت داده‌ها
    style.configure("Alt.Treeview.Heading", font=("Dubai", 15)) 
    table = Treeview(table_frame, show="headings", height=100, style="Alt.Treeview")
    


    table.pack(padx=(0,10), pady=10, fill=BOTH)

    scrollbar_y["command"] = table.yview
    table.tag_configure('evenrow', background='#f0f0f0')  # خاکستری روشن
    table.tag_configure('oddrow', background='#d0d0d0') 

    #endregion


    form.mainloop() 

def enter_form(database, color1, color2, color3):

    def book_click():

        for widgets in rbutton_frame.winfo_children():
            widgets.destroy()

        for widgets in title_frame.winfo_children():
                widgets.destroy()

        for widgets in main_entry_frame.winfo_children():
            widgets.destroy()

        for item in table.get_children():
            table.delete(item)

        def show_table():

            

            for item in table.get_children():
                table.delete(item)

            DATABASE_DIR = 'database'
            DATABASE_PATH = os.path.join(DATABASE_DIR, f'{database}.db')
            connection = sqlite3.connect(DATABASE_PATH)
            cursor = connection.cursor()
            cursor.execute('''
            CREATE TABLE IF NOT EXISTS day (
                date BLOB NOT NULL,
                cash INTEGER,
                pose INTEGER
            )
            ''')
            cursor.execute("""
                SELECT date, cash, pose
                FROM day
                ORDER BY CAST(date AS TEXT) ASC;   
            """)
            rows = cursor.fetchall()
            connection.close()

            data=[]


            for row in rows:

                data.append(row) 


            data_sorted = sorted(
                data,
                key=lambda r: tuple(map(int, r[0].split("-")[::-1])),
                reverse=True
            )

             

            for i, row in enumerate(data_sorted):
                number = i+1
                date = row[0]
                cash = row[1]
                pose = row[2]
                cash_ = int(str(pose).replace(",", "").strip())
            

                pose_ = int(str(cash).replace(",", "").strip())

                sum_ = cash_ + pose_
                sum_ = f'{sum_: ,}'
                        

                tag = 'oddrow' if i % 2 == 0 else 'evenrow'
                table.insert("", "end", values=(sum_, pose, cash, date, number), tags=(tag,))
            

            current_date = jdatetime.datetime.now()

            day_entry.delete(0, END)
            month_entry.delete(0, END)
            year_entry.delete(0, END)

            day_entry.insert(0, current_date.strftime('%d'))
            month_entry.insert(0, current_date.strftime('%m'))
            year_entry.insert(0, current_date.strftime('%Y'))

        def add_btn():

                
            reciev_date = (f'{year_entry.get()}-{month_entry.get()}-{day_entry.get()}')
            reciev_cash = 0
            reciev_pose = 0
            
            CheckAddDay(date = reciev_date , cash = reciev_cash, pose = reciev_pose, database= database)

            show_table()

        def remove_btn():

            selected_item = table.selection()

            if selected_item:  
                for item in selected_item:
                    values = table.item(item, 'values')
                    
                    number = values[4]
                    date = values[3]
                    cash = values[2]
                    pose = values[1]

                CheckDeleteDay(number = number, date = date , cash = cash , pose = pose , database=database)   
                threading.Thread(target= show_table).start()   
                    
            else:
                msg.showerror("Error", "!لطفا ردیفی برای حذف کردن انتخاب کنید")

        def edit_btn():

            selected_item = table.selection()

            if selected_item:  

                for item in selected_item:
                    values = table.item(item, 'values')
                    
                    number = values[4]
                    date = values[3]
                    cash = values[2]
                    pose = values[1]

                def edit_in_btn():

                    reciev_date = (f'{year_entry.get()}-{month_entry.get()}-{day_entry.get()}')
                    result = CheckEditDay(new_date = reciev_date ,old_date = date, database= database)
                    if result:
                        form.quit()
                        form.destroy()
                        show_table()


                form = Tk()
                form.title(f"Edit {date}")

                form_width = 400
                form_height = 140
                left_pad = (form.winfo_screenwidth()//2) - (form_width//2) - 150
                top_pad = (form.winfo_screenheight()//2) - (form_height//2) - 60
                form.geometry(f"{form_width}x{form_height}+{left_pad}+{top_pad}")
                form.configure(bg=color1)
                form.overrideredirect(False)
                style = ttk.Style()
                style.configure("Table.TFrame", background=color1)


                #region frame
                button_entry_frame = Frame(master=form, height=100, width=140, bg=color1)
                button_entry_frame.pack(side=LEFT)
                button_entry_frame.propagate(False)


                entry_frame = Frame(master=form, height=100, width=200, bg=color1)
                entry_frame.pack(side=LEFT)
                entry_frame.propagate(False)

                title_entry_frame = Frame(master=entry_frame, height=50, width=200, bg=color1)
                title_entry_frame.pack(side=TOP)
                title_entry_frame.propagate(False)

                box_entry_frame = Frame(master=entry_frame, height=50, width=200, bg=color1)
                box_entry_frame.pack(side=TOP)
                box_entry_frame.propagate(False)
                #endregion

                #region entry

                date_label= ttk.Label(
                master=title_entry_frame,
                text='تاریخ',
                font=("Dubai", 12, 'bold'),
                compound=TOP,
                background=color1

                )
                date_label.pack(side=TOP, pady=(5,0),  fill=Y, padx=(0,50))

                day_entry=Entry(
                master=box_entry_frame,
                justify='center',
                width=6
                )
                day_entry.pack(fill=BOTH, expand=False, side=RIGHT, padx=(0,50))

                month_entry=Entry(
                    master=box_entry_frame,
                    justify='center',
                    width=6
                )
                month_entry.pack(fill=BOTH, expand=False, side=RIGHT)

                year_entry=Entry(
                    master=box_entry_frame,
                    justify='center',
                    width=8
                )
                year_entry.pack(fill=BOTH, expand=False, side=RIGHT)

                current_date = jdatetime.datetime.now()

                day_entry.delete(0, END)
                month_entry.delete(0, END)
                year_entry.delete(0, END)

                day_entry.insert(0, current_date.strftime('%d'))
                month_entry.insert(0, current_date.strftime('%m'))
                year_entry.insert(0, current_date.strftime('%Y'))


                button = Button(
                button_entry_frame, 
                text="ویرایش", 
                bg=color2, 
                fg="#DAE459", 
                font=("Dubai", 12, 'bold'),
                command= edit_in_btn,
                width=10
                )
                button.pack(side = RIGHT, pady=(40,0), padx=(0,20))

                #endregion



                form.mainloop() 
                    
            else:
                msg.showerror("Error", "!لطفا ردیفی برای ویرایش کردن انتخاب کنید")

            


        book_label= ttk.Label(
            master=title_frame,
            text='دفتر',
            font=("Dubai", 15, 'bold'),
            compound=TOP,
            background=color3

        )
        book_label.pack(side=TOP, pady=(5,0),  fill=Y)

        #region button

        button = Button(
            rbutton_frame, 
            text="دفتر", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12),
            command= book_click,
            width=20)
        button.pack(pady=(30,8), padx=0)

        button = Button(
            rbutton_frame, 
            text="بدهی ها", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= debt_click,
            width=20)
        button.pack(padx=0)

 
     #endregion

        #region frame

        button_entry_frame = Frame(master=main_entry_frame, height=30, width=300, bg=color3)
        button_entry_frame.pack(side=LEFT, fill=Y)
        button_entry_frame.propagate(False)

        edit_frame = Frame(master=main_entry_frame, height=30, width=250, bg=color3)
        edit_frame.pack(side=RIGHT, fill=Y)
        edit_frame.propagate(False)

        entry_frame = Frame(master=main_entry_frame, height=30, width=400, bg=color3)
        entry_frame.pack(side=LEFT, fill=Y)
        entry_frame.propagate(False)

        title_entry_frame = Frame(master=entry_frame, height=50, width=200, bg=color3)
        title_entry_frame.pack(side=TOP)
        title_entry_frame.propagate(False)

        box_entry_frame = Frame(master=entry_frame, height=40, width=190, bg=color3)
        box_entry_frame.pack(side=TOP)
        box_entry_frame.propagate(False)

        #endregion

        #region entry

        date_label= ttk.Label(
            master=title_entry_frame,
            text='تاریخ',
            font=("Dubai", 12),
            compound=TOP,
            background=color3

        )
        date_label.pack(side=TOP, pady=(5,0),  fill=Y, padx=(0,50))

        day_entry=Entry(
            master=box_entry_frame,
            justify='center',
            width=6
        )
        day_entry.pack(fill=BOTH, expand=False, side=RIGHT, padx=(0,50))

        month_entry=Entry(
            master=box_entry_frame,
            justify='center',
            width=6
        )
        month_entry.pack(fill=BOTH, expand=False, side=RIGHT)

        year_entry=Entry(
            master=box_entry_frame,
            justify='center',
            width=8
        )
        year_entry.pack(fill=BOTH, expand=False, side=RIGHT)

        #endregion

        #region button

        button = Button(
        edit_frame, 
        text="ویرایش", 
        bg=color2, 
        fg="#DAE459", 
        font=("Dubai", 12, 'bold'),
        command= edit_btn,
        width=10
        )
        button.pack(side=LEFT,pady=6, padx=(0,0))

        button = Button(
        button_entry_frame, 
        text="اضافه", 
        bg=color2, 
        fg="#82E171", 
        font=("Dubai", 12, 'bold'),
        command= add_btn,
        width=10
        )
        button.pack(side=RIGHT,pady=6, padx=(0,0))

        button = Button(
        button_entry_frame, 
        text="حذف", 
        bg=color2, 
        fg="#EE4E4E", 
        font=("Dubai", 12, 'bold'),
        command= remove_btn,
        width=10
        )
        button.pack(side=RIGHT,pady=5, padx=10)

        #endregion

        #region table

        table['columns'] = ('5','4','3', '2', '1')

        table.column('#0', width=0, stretch=NO)
        table.column('5', width=250, anchor='center')
        table.column('4', width=150, anchor='center')
        table.column('3', width=150, anchor='center')
        table.column('2', width=150, anchor='center') 
        table.column('1', width=5, anchor='center')

        table.heading('#0', text='', anchor='center') 
        table.heading('5', text='درآمد کل', anchor='center') 
        table.heading('4', text="پوز", anchor='center') 
        table.heading('3', text='نقد', anchor='center')
        table.heading('2', text='تاریخ', anchor='center')
        table.heading('1', text='#', anchor='center')

        #endregion

        
        table.pack(padx=(0,10), pady=10, fill=BOTH)
        table.bind("<Double-1>", click_open_day)

        show_table()

    def click_open_day(event):

        def show_table():


            for item in table.get_children():
                table.delete(item)

            for item in storage.get_children():
                storage.delete(item)

            DATABASE_DIR = 'database'
            DATABASE_PATH = os.path.join(DATABASE_DIR, 'admin.db')
            connection = sqlite3.connect(DATABASE_PATH)
            cursor = connection.cursor()
            cursor.execute('''
            CREATE TABLE IF NOT EXISTS storage (
                med BLOB NOT NULL,
                poranian INTEGER,
                toroski INTEGER,
                store INTEGER
            )
            ''')
            cursor.execute(f"""
                SELECT {database}, med
                FROM storage
            """)
            rows = cursor.fetchall()
            cursor.close()

            data = []

            for row in rows:
                
                data.append(row)  

            for row in data:
                storage.insert("", END, values=row)

            

            DATABASE_DIR = 'database'
            DATABASE_PATH = os.path.join(DATABASE_DIR, f'{database}.db')
            connection = sqlite3.connect(DATABASE_PATH)
            cursor = connection.cursor()
            cursor.execute(f'''
            CREATE TABLE IF NOT EXISTS "{id_date}" (
                name BLOB NOT NULL,  
                med BLOB NOT NULL,
                amount INTEGER,
                cash INTEGER,
                pose_cash BLOB NOT NULL
            )
            ''')
            cursor.execute(f'SELECT * FROM "{id_date}"')
            rows = cursor.fetchall()

            data=[]

            


            for row in rows:

                data.append(row)  

            data.reverse()

            for i, row in enumerate(data):
                number = i+1
                name = row[0]
                med = row[1]
                amount = row[2]
                cash = row[3]
                pose_cash = row[4]

                tag = 'oddrow' if i % 2 == 0 else 'evenrow'
                table.insert("", "end", values=(pose_cash, cash, amount, med, name, number), tags=(tag,))
        

            money_entry.delete(0,END)
            patient_entry.delete(0, END)
            number_var.set('')
            sel_val.set('')
            pose_cash_var.set('')

        def add_btn():

            date = id_date
            reciev_name = patient_entry.get()
            reciev_med = sel_val.get()
            reciev_amount = number_var.get()
            reciev_cash = money_var.get()
            reciev_pose_cash = pose_cash_var.get()
            

            if reciev_name and reciev_med :
                err = CheckAddPattient( date = date, name = reciev_name, med = reciev_med, amount = reciev_amount , cash = reciev_cash, pose_cash = reciev_pose_cash, database= database)


                if err.result:
                    show_table()

        def remove_btn():

            selected_item = table.selection()

            if selected_item:  
                for item in selected_item:
                    values = table.item(item, 'values')
                    date =  id_date
                    name = values[4]
                    med = values[3]
                    amount = values[2]
                    cash = values[1]
                    pose_cash = values[0]


                CheckDeletePattient( date = date, name = name, med = med, amount = amount , cash = cash, pose_cash = pose_cash, database= database)   
                show_table()   
                    
            else:
                msg.showerror("Error", "!لطفا ردیفی برای حذف کردن انتخاب کنید")


        selected_item = table.focus()

        item_values = table.item(selected_item, 'values')

        id_date = item_values[3]


        for widgets in title_frame.winfo_children():
                widgets.destroy()

        for widgets in rbutton_frame.winfo_children():
                widgets.destroy()

        for widgets in main_entry_frame.winfo_children():
            widgets.destroy()

        for item in table.get_children():
            table.delete(item)

        #region first


        title_label= ttk.Label(
            master=title_frame,
            text=id_date,
            font=("Dubai", 15, 'bold'),
            compound=TOP,
            background=color3

        )
        title_label.pack(side=TOP, pady=(5,0),  fill=Y)


        table['columns'] = ('6','5','4','3', '2', '1')

        table.column('#0', width=0, stretch=NO)
        table.column('6', width=150, anchor='center')
        table.column('5', width=150, anchor='center')
        table.column('4', width=150, anchor='center')
        table.column('3', width=150, anchor='center')
        table.column('2', width=150, anchor='center') 
        table.column('1', width=5, anchor='center')

        table.heading('#0', text='', anchor='center') 
        table.heading('2', text='نام بیمار', anchor='center') 
        table.heading('3', text='دارو', anchor='center') 
        table.heading('4', text="تعداد", anchor='center') 
        table.heading('5', text='مبلغ', anchor='center')
        table.heading('6', text='نحوه پرداخت', anchor='center')
        table.heading('1', text='#', anchor='center')
        table.pack(padx=(0,10), pady=10, fill=BOTH)
        table.unbind("<Double-1>")


        #endregion

        #region frame

        right_entry_frame = Frame(master=main_entry_frame, height=30, width=600, bg=color3)
        right_entry_frame.pack(side=RIGHT, fill=Y, padx=(0,60))
        right_entry_frame.propagate(False)

        title_entry_frame = Frame(master=right_entry_frame, height=50, width=600, bg=color3)
        title_entry_frame.pack(side=TOP, fill=Y)
        title_entry_frame.propagate(False)

        box_entry_frame = Frame(master=right_entry_frame, height=30, width=600, bg=color3)
        box_entry_frame.pack(side=TOP, fill=Y)
        box_entry_frame.propagate(False)

        

        left_entry_frame = Frame(master=main_entry_frame, height=30, width=400, bg=color3)
        left_entry_frame.pack(side=LEFT, fill=Y)
        left_entry_frame.propagate(False)

        check1_entry_frame = LabelFrame(master=left_entry_frame, height=80, width=100, bg=color3, labelanchor="n")
        check1_entry_frame.pack(side=RIGHT, pady=10, padx=(10,30))
        check1_entry_frame.propagate(False)

        # check2_entry_frame = LabelFrame(master=left_entry_frame, height=80, width=120, bg=color3, labelanchor="n")
        # check2_entry_frame.pack(side=RIGHT, pady=10, padx=10)
        # check2_entry_frame.propagate(False)


        back_button_frame = Frame(master=rbutton_frame, height=30, width=150, bg=color3)
        back_button_frame.pack(side=RIGHT, fill=Y)
        back_button_frame.propagate(False)

        add_button_frame = Frame(master=rbutton_frame, height=30, width=150, bg=color3)
        add_button_frame.pack(side=LEFT, fill=Y)
        add_button_frame.propagate(False)


        #endregion

        #region button

        button = Button(
        back_button_frame, 
        text="بازگشت", 
        bg=color2, 
        fg="white", 
        font=("Dubai", 12),
        command= book_click,
        width=10)
        button.pack(pady=50, padx=0)

        button = Button(
        add_button_frame, 
        text="اضافه", 
        bg=color2, 
        fg="#82E171", 
        font=("Dubai", 12),
        command= add_btn,
        width=10
        )
        button.pack(side=TOP,pady=(30,6), padx=(30,0))

        button = Button(
        add_button_frame, 
        text="حذف", 
        bg=color2, 
        fg="#EE4E4E", 
        font=("Dubai", 12),
        command= remove_btn,
        width=10
        )
        button.pack(side=TOP,pady=5, padx=(30,0))

        #endregion

        #region checkbutton

        pose_cash_var = StringVar(value="")  

        chash = Checkbutton(
            check1_entry_frame, text='نقد',
            variable=pose_cash_var, onvalue='نقد', offvalue='',
            font=("Dubai", 12), background=color3
        )
        chash.pack(pady=(0,0), padx=(0,0))

        pose = Checkbutton(
            check1_entry_frame, text='پوز',
            variable=pose_cash_var, onvalue='پوز', offvalue='',
            font=("Dubai", 12), background=color3
        )
        pose.pack(padx=(0,0))


        #endregion 
        
        #region label

        patient= ttk.Label(
            master=title_entry_frame,
            text='نام',
            font=("Dubai", 12),
            compound=TOP,
            background=color3

        )
        patient.pack(side=RIGHT, pady=(5,0),  fill=Y, padx=(0,140))

        med= ttk.Label(
            master=title_entry_frame,
            text='دارو',
            font=("Dubai", 12),
            compound=TOP,
            background=color3

        )
        med.pack(side=RIGHT, pady=(5,0),  fill=Y, padx=(0,100))

        number= ttk.Label(
            master=title_entry_frame,
            text='تعداد',
            font=("Dubai", 12),
            compound=TOP,
            background=color3

        )
        number.pack(side=RIGHT, pady=(5,0),  fill=Y, padx=(0,90))

        money= ttk.Label(
            master=title_entry_frame,
            text='مبلغ',
            font=("Dubai", 12),
            compound=TOP,
            background=color3

        )
        money.pack(side=RIGHT, pady=(5,0),  fill=Y, padx=(0,90))



        #endregion

        #region entry

        patient_entry=Entry(
            master=box_entry_frame,
            justify='center',
            width=13,
            font=("Dubai", 12),
            
        )
        patient_entry.pack(fill=BOTH, expand=False, side=RIGHT, padx=(2,90))

        number_var = StringVar()

        sel_val= StringVar(value="")
        options = ["اپیوم", "شربت متادون" , "ظرف", "متادون40",'متادون20','B2', 'متادون5', 'B0.4', 'تشکیل پرونده','تسویه']
        combo = Combobox(
            box_entry_frame, 
            values=options, 
            state="readonly", 
            justify='center',
            style="Centered.TCombobox",
            textvariable=sel_val,
            font=("Dubai", 12),
            width=10
            ) 
        combo.current(0)  
        combo.pack( side=RIGHT, padx=2)

        def on_pick(event=None):


            if sel_val.get() == 'تشکیل پرونده' or sel_val.get() == 'تسویه':
                number_var.set('_____')
            else:
                number_var.set("")  
        combo.bind("<<ComboboxSelected>>", on_pick)

  

      

        number_entry=Entry(
            master=box_entry_frame,
            justify='center',
            textvariable=number_var,
            width=13,
            font=("Dubai", 12),
            
        )
        number_entry.pack(fill=BOTH, expand=False, side=RIGHT, padx=2)

        PLACEHOLDER_COLOR = "#9aa0a6"
        TEXT_COLOR = "#111111"

        def show_placeholder(e, text, color=PLACEHOLDER_COLOR):
            e.delete(0, "end")
            e.insert(0, text)
            e.config(fg=color)

        def attach_clear_on_focus(e, normal=TEXT_COLOR, ph_color=PLACEHOLDER_COLOR):
            e.bind("<FocusIn>", lambda ev: (e.delete(0, "end"), e.config(fg=normal))
                if e.cget("fg")==ph_color else None)
       

        money_var = StringVar()
        money_entry = Entry(
            box_entry_frame,
            textvariable=money_var,
            font=("Dubai", 12),
            width=14,
            justify='center',
        )
        money_entry.pack(fill=BOTH, expand=False, side=RIGHT, padx=2)


        attach_clear_on_focus(money_entry)

        def on_change(*_):
            s = number_var.get().strip().replace(",", "")
            if s in ("", "+", "-"):
                show_placeholder(money_entry, "")
                return
            try:
                if sel_val.get() == 'متادون5' :
                    val = int(s) * 3000
                elif sel_val.get() == 'متادون20' :
                    val = int(s) * 8000
                elif sel_val.get() == 'متادون40' :
                    val = int(s) *16000
                elif sel_val.get() == 'شربت متادون' :
                    val = int(s) *1500
                elif sel_val.get() == 'B2' :
                    val = int(s) *5000          
                elif sel_val.get() == 'B0.4' :
                    val = int(s) * 2000
                elif sel_val.get() == 'اپیوم' :
                    val = int(s) *4500
                elif sel_val.get() == 'تشکیل پرونده' :
                    val = 60000
                else:
                    val = 0
                show_placeholder(money_entry, f"{val:,}")
            except ValueError:
                show_placeholder(money_entry, "نامعتبر")

        number_var.trace_add("write", on_change)
        on_change()

        #از اینجا تغییر



        money_entry._fmt_busy = False


        def fmt_live(*_):
            # اگر خودمان داریم فرمت می‌کنیم، کاری نکن
            if getattr(money_entry, "_fmt_busy", False):
                return

            text_before = money_entry.get()
            if text_before is None:
                return

            # فقط ارقام و ویرگول مجازند؛ اگر چیز دیگری هست، فعلاً دست نمی‌زنیم
            if any((not ch.isdigit()) and ch != "," for ch in text_before):
                return

            # تعداد «ارقام» قبل از مکان‌نما در متن فعلی (با ویرگول)
            cur_idx = money_entry.index("insert")
            digits_before = sum(ch.isdigit() for ch in text_before[:cur_idx])

            # حذف ویرگول‌ها
            s_raw = text_before.replace(",", "")
            if s_raw and not s_raw.isdigit():
                return

            new_text = f"{int(s_raw):,}" if s_raw else ""

            # اگر تغییری نکرده، برگرد
            if new_text == text_before:
                return

            # شروع فرمت؛ جلوی رئانتری را بگیر
            money_entry._fmt_busy = True
            try:
                # ست کردن متن جدید
                money_var.set(new_text)

                # محاسبهٔ ایندکس جدید کرسر بر اساس digits_before
                cnt = 0
                target_idx = len(new_text)  # پیش‌فرض ته متن
                total_digits = sum(ch.isdigit() for ch in new_text)

                # اگر تعداد ارقام قبل از کرسر بیشتر از کل ارقام شد، کلَمپ کن
                if digits_before > total_digits:
                    digits_before = total_digits

                if digits_before == 0:
                    target_idx = 0
                else:
                    for i, ch in enumerate(new_text):
                        if ch.isdigit():
                            cnt += 1
                            if cnt == digits_before:
                                target_idx = i + 1
                                break

                # گذاشتن مکان‌نما بعد از اینکه Tk تغییرات را اعمال کرد
                def _place_cursor():
                    try:
                        money_entry.icursor(target_idx)
                    finally:
                        money_entry._fmt_busy = False

                money_entry.after_idle(_place_cursor)

            except Exception:
                # در صورت خطا فلگ را آزاد کن تا گیر نکنیم
                money_entry._fmt_busy = False

        # وصل کردن تریس بعد از تعریف تابع
        money_var.trace_add("write", fmt_live)


       

        #endregion

        show_table()
   
    def debt_click():

        def show_table():

            for item in table.get_children():
                table.delete(item)

            DATABASE_DIR = 'database'
            DATABASE_PATH = os.path.join(DATABASE_DIR, f'{database}.db')
            connection = sqlite3.connect(DATABASE_PATH)
            cursor = connection.cursor()
            cursor.execute('''
            CREATE TABLE IF NOT EXISTS dept (
                name BLOB NOT NULL,
                cash INTEGER
            )
            ''')
            cursor.execute(f'SELECT * FROM dept')
            rows = cursor.fetchall()
            cursor.close()

            data=[]


            for row in rows:

                data.append(row) 


            data.reverse()

            for i, row in enumerate(data):
                number = i+1
                name = str(row[0]).replace("_", " ").strip()
                cash = row[1]

                tag = 'oddrow' if i % 2 == 0 else 'evenrow'
                table.insert("", "end", values=(cash, name, number), tags=(tag,))
        

            name_entry.delete(0, END)

        def add_btn():

            name = str(name_entry.get()).replace(" ", "_").strip()


            reciev_name = name
            reciev_cash = 0
            
            
            CheckAddDept(name = reciev_name , cash = reciev_cash, database= database)

            threading.Thread(target= show_table).start()

        def remove_btn():

            selected_item = table.selection()

            if selected_item:  
                for item in selected_item:
                    values = table.item(item, 'values')
                    
                    number = values[2]
                    name = str(values[1]).replace(" ", "_").strip()
                    cash = values[0]

                CheckDeleteDept(number = number, name = name , cash = cash , database=database)   
                threading.Thread(target= show_table).start()   
                    
            else:
                msg.showerror("Error", "!لطفا ردیفی برای حذف کردن انتخاب کنید")


        for widgets in rbutton_frame.winfo_children():
            widgets.destroy()

        for widgets in title_frame.winfo_children():
                widgets.destroy()

        for widgets in main_entry_frame.winfo_children():
            widgets.destroy()

        for item in table.get_children():
            table.delete(item)


        #region frame

        button_entry_frame = Frame(master=main_entry_frame, height=30, width=300, bg=color3)
        button_entry_frame.pack(side=LEFT, fill=Y)
        button_entry_frame.propagate(False)

        entry_frame = Frame(master=main_entry_frame, height=30, width=400, bg=color3)
        entry_frame.pack(side=LEFT, fill=Y)
        entry_frame.propagate(False)

        title_entry_frame = Frame(master=entry_frame, height=50, width=200, bg=color3)
        title_entry_frame.pack(side=TOP)
        title_entry_frame.propagate(False)

        box_entry_frame = Frame(master=entry_frame, height=40, width=190, bg=color3)
        box_entry_frame.pack(side=TOP)
        box_entry_frame.propagate(False)

        #endregion

        

        book_label= ttk.Label(
            master=title_frame,
            text='بدهی ها',
            font=("Dubai", 15, 'bold'),
            compound=TOP,
            background=color3

        )
        book_label.pack(side=TOP, pady=(5,0),  fill=Y)

        #region button

        button = Button(
        button_entry_frame, 
        text="اضافه", 
        bg=color2, 
        fg="#82E171", 
        font=("Dubai", 12, 'bold'),
        command= add_btn,
        width=10
        )
        button.pack(side=RIGHT,pady=6, padx=(0,0))

        button = Button(
        button_entry_frame, 
        text="حذف", 
        bg=color2, 
        fg="#EE4E4E", 
        font=("Dubai", 12, 'bold'),
        command= remove_btn,
        width=10
        )
        button.pack(side=RIGHT,pady=5, padx=10)

        
        button = Button(
            rbutton_frame, 
            text="دفتر", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12),
            command= book_click,
            width=20)
        button.pack(pady=(30,8), padx=0)

        button = Button(
            rbutton_frame, 
            text="بدهی ها", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12), 
            command= debt_click,
            width=20)
        button.pack(padx=0)

       
        #endregion

        #region table

        table['columns'] = ('3', '2', '1')

        table.column('#0', width=0, stretch=NO)
        table.column('3', width=150, anchor='center')
        table.column('2', width=150, anchor='center') 
        table.column('1', width=5, anchor='center')

        table.heading('#0', text='', anchor='center') 
        table.heading('3', text='بدهی', anchor='center')
        table.heading('2', text='نام بیمار', anchor='center')
        table.heading('1', text='#', anchor='center')

        table.pack(padx=(0,10), pady=10, fill=BOTH)
        table.bind("<Double-1>", click_open_dept_click)

        #endregion


        date_label= ttk.Label(
            master=title_entry_frame,
            text='نام بیمار',
            font=("Dubai", 12),
            compound=TOP,
            background=color3

        )
        date_label.pack(side=TOP, pady=(5,0),  fill=Y, padx=(0,50))

        name_entry=Entry(
            master=box_entry_frame,
            justify='center',
            width=20,
            font=("Dubai", 12),
        )
        name_entry.pack(fill=BOTH, expand=False, side=RIGHT, padx=(0,60))

        show_table()

    def click_open_dept_click(event):

        selected_item = table.focus()

        item_values = table.item(selected_item, 'values')

        id_name = str(item_values[1]).replace(" ", "_").strip()

        def show_table():

            for item in table.get_children():
                table.delete(item)

            DATABASE_DIR = 'database'
            DATABASE_PATH = os.path.join(DATABASE_DIR, f'{database}.db')
            connection = sqlite3.connect(DATABASE_PATH)
            cursor = connection.cursor()
            cursor.execute(f'''
            CREATE TABLE IF NOT EXISTS {id_name} (
                date BLOB NOT NULL,  
                cash INTEGER
            )
            ''')
            cursor.execute(f'SELECT * FROM {id_name}')
            rows = cursor.fetchall()
            cursor.close()

            data=[]


            for row in rows:

                data.append(row)  

            data.reverse()

            for i, row in enumerate(data):
                number = i+1
                date = row[0]
                cash = row[1]

                tag = 'oddrow' if i % 2 == 0 else 'evenrow'
                table.insert("", "end", values=(cash, date, number), tags=(tag,))
        

            money_entry.delete(0,END)
            current_date = jdatetime.datetime.now()

            day_entry.delete(0, END)
            month_entry.delete(0, END)
            year_entry.delete(0, END)

            day_entry.insert(0, current_date.strftime('%d'))
            month_entry.insert(0, current_date.strftime('%m'))
            year_entry.insert(0, current_date.strftime('%Y'))

        def add_btn():

            text = name_var.get()
            reciev_date = (f'{year_entry.get()}-{month_entry.get()}-{day_entry.get()}')
            reciev_name = id_name
            if text == 'تسویه':
                reciev_cash = f'+{money_entry.get()}'
                err = CheckAddSettel(date = reciev_date, name = reciev_name , cash = reciev_cash, database= database)
                if err.result:
                    show_table()
            elif text == "افزودن":
                reciev_cash = f'-{money_entry.get()}'
                err = CheckAddSettel(date = reciev_date, name = reciev_name , cash = reciev_cash, database= database)
                if err.result:
                    show_table()

            else:
                
                messagebox.showerror("Error", '!تسویه یا افزودن را انتخاب کنید')

        def remove_btn():

            selected_item = table.selection()

            if selected_item:  
                for item in selected_item:
                    values = table.item(item, 'values')
                    name =  id_name
                    date = values[1]
                    cash = values[0]

                CheckDeleteSettel(name= name, date = date , cash = cash , database=database)   
                show_table()   
                    
            else:
                msg.showerror("Error", "!لطفا ردیفی برای حذف کردن انتخاب کنید")

        def settle_btn():

            name_var.set("تسویه")
            name_label.configure(foreground="#2D6D27")

        def deptadd_btn():

            name_var.set("افزودن")
            name_label.configure(foreground="#8a1616")
        

        for widgets in rbutton_frame.winfo_children():
            widgets.destroy()

        for widgets in title_frame.winfo_children():
                widgets.destroy()

        for widgets in main_entry_frame.winfo_children():
            widgets.destroy()

        for item in table.get_children():
            table.delete(item)

        title_label= ttk.Label(
            master=title_frame,
            text=id_name,
            font=("Dubai", 15, 'bold'),
            compound=TOP,
            background=color3

        )
        title_label.pack(side=TOP, pady=(5,0),  fill=Y)

        

        book_label= ttk.Label(
            master=title_frame,
            text="تسویه بدهی",
            font=("Dubai", 15, 'bold'),
            compound=TOP,
            background=color3

        )
        book_label.pack(side=TOP, pady=(5,0),  fill=Y)

        #region frame

        back_button_frame = Frame(master=rbutton_frame, height=30, width=150, bg=color3)
        back_button_frame.pack(side=RIGHT, fill=Y)
        back_button_frame.propagate(False)

        add_button_frame = Frame(master=rbutton_frame, height=30, width=150, bg=color3)
        add_button_frame.pack(side=LEFT, fill=Y)
        add_button_frame.propagate(False)

        button_entry_frame = Frame(master=main_entry_frame, height=30, width=250, bg=color3)
        button_entry_frame.pack(side=LEFT, fill=Y)
        button_entry_frame.propagate(False)

        entry_frame = Frame(master=main_entry_frame, height=30, width=450, bg=color3)
        entry_frame.pack(side=LEFT, fill=Y)
        entry_frame.propagate(False)

        main_title_frame = Frame(master=main_entry_frame, height=30, width=300, bg=color3)
        main_title_frame.pack(side=LEFT, fill=Y)
        main_title_frame.propagate(False)

        title_entry_frame = Frame(master=entry_frame, height=50, width=200, bg=color3)
        title_entry_frame.pack(side=TOP, fill=X)
        title_entry_frame.propagate(False)

        box_entry_frame = Frame(master=entry_frame, height=40, width=190, bg=color3)
        box_entry_frame.pack(side=TOP, fill=X)
        box_entry_frame.propagate(False)

        #endregion

        #region button

        button = Button(
            button_entry_frame, 
            text="اضافه", 
            bg=color2, 
            fg="#82E171", 
            font=("Dubai", 12, 'bold'),
            command= add_btn,
            width=10
        )
        button.pack(side=RIGHT,pady=6, padx=(0,0))

        button = Button(
            button_entry_frame, 
            text="حذف", 
            bg=color2, 
            fg="#EE4E4E", 
            font=("Dubai", 12, 'bold'),
            command= remove_btn,
            width=10
        )
        button.pack(side=RIGHT,pady=5, padx=10)

        button = Button(
            back_button_frame, 
            text="بازگشت", 
            bg=color2, 
            fg="white", 
            font=("Dubai", 12),
            command= debt_click,
            width=10
        )
        button.pack(pady=50, padx=0)

        button = Button(
            add_button_frame, 
            text="تسویه", 
            bg=color2, 
            fg="#82E171", 
            font=("Dubai", 12),
            command= settle_btn,
            width=10
        )
        button.pack(side=TOP,pady=(30,6), padx=(30,0))

        button = Button(
            add_button_frame, 
            text="افزودن", 
            bg=color2, 
            fg="#EE4E4E", 
            font=("Dubai", 12),
            command= deptadd_btn,
            width=10
        )
        button.pack(side=TOP,pady=5, padx=(30,0))

     #endregion

        #region table

        table['columns'] = ('3', '2', '1')

        table.column('#0', width=0, stretch=NO)
        table.column('3', width=150, anchor='center')
        table.column('2', width=150, anchor='center') 
        table.column('1', width=5, anchor='center')

        table.heading('#0', text='', anchor='center') 
        table.heading('3', text='بدهی', anchor='center')
        table.heading('2', text='تاریخ', anchor='center')
        table.heading('1', text='#', anchor='center')

        #endregion

        #region entry

        name_var = StringVar(value='')

        name_label= ttk.Label(
                master=main_title_frame,
                textvariable=name_var,
                font=("Dubai", 16, 'bold'),
                compound=TOP,
                background=color3,
                foreground="#2D6D27"

            )
        name_label.pack(side=LEFT, pady=(20,50),   padx=(70,0))

       

        date_label= ttk.Label(
            master=title_entry_frame,
            text='تاریخ',
            font=("Dubai", 12),
            compound=TOP,
            background=color3

        )
        date_label.pack(side=RIGHT, pady=(5,0),   padx=(0,110))

        cash_label= ttk.Label(
            master=title_entry_frame,
            text='مبلغ',
            font=("Dubai", 12),
            compound=TOP,
            background=color3

        )
        cash_label.pack(side=RIGHT, pady=(5,0),  padx=(0,110))

        day_entry=Entry(
            master=box_entry_frame,
            justify='center',
            width=4,
            font=("Dubai", 12),
        )
        day_entry.pack(fill=BOTH, expand=False, side=RIGHT, padx=(0,50))
        day = 'روز'
        day_entry.insert(0, day)

        month_entry=Entry(
            master=box_entry_frame,
            justify='center',
            width=4,
            font=("Dubai", 12),
        )
        month_entry.pack(fill=BOTH, expand=False, side=RIGHT)
        month = 'ماه'
        month_entry.insert(0, month)

        year_entry=Entry(
            master=box_entry_frame,
            justify='center',
            width=6,
            font=("Dubai", 12),
        )
        year_entry.pack(fill=BOTH, expand=False, side=RIGHT)
        year = 'سال'
        year_entry.insert(0, year)

       

        money_var = StringVar()
        money_entry=Entry(
            master=box_entry_frame,
            textvariable=money_var,
            justify='center',
            width=14,
            font=("Dubai", 12),
        )
        money_entry.pack(fill=BOTH, expand=False, side=RIGHT, padx=(0,2))

        money_entry._fmt_busy = False

        def fmt_live(*_):
            
            if getattr(money_entry, "_fmt_busy", False):
                return

            text_before = money_entry.get()
            if text_before is None:
                return

            
            if any((not ch.isdigit()) and ch != "," for ch in text_before):
                return

            
            cur_idx = money_entry.index("insert")
            digits_before = sum(ch.isdigit() for ch in text_before[:cur_idx])

            
            s_raw = text_before.replace(",", "")
            if s_raw and not s_raw.isdigit():
                return

            new_text = f"{int(s_raw):,}" if s_raw else ""

           
            if new_text == text_before:
                return

            
            money_entry._fmt_busy = True
            try:
                
                money_var.set(new_text)

                
                cnt = 0
                target_idx = len(new_text)  
                total_digits = sum(ch.isdigit() for ch in new_text)

                
                if digits_before > total_digits:
                    digits_before = total_digits

                if digits_before == 0:
                    target_idx = 0
                else:
                    for i, ch in enumerate(new_text):
                        if ch.isdigit():
                            cnt += 1
                            if cnt == digits_before:
                                target_idx = i + 1
                                break

                
                def _place_cursor():
                    try:
                        money_entry.icursor(target_idx)
                    finally:
                        money_entry._fmt_busy = False

                money_entry.after_idle(_place_cursor)

            except Exception:
               
                money_entry._fmt_busy = False

        
        money_var.trace_add("write", fmt_live)

        #endregion

        show_table()


    form = Tk()
    form.title("SepidehS3")

    form_width = 1300
    form_height = 700
    left_pad = (form.winfo_screenwidth()//2) - (form_width//2) - 5
    top_pad = (form.winfo_screenheight()//2) - (form_height//2) - 20
    form.geometry(f"{form_width}x{form_height}+{left_pad}+{top_pad}")
    form.configure(bg=color1)
    form.overrideredirect(False)
    style = ttk.Style()
    style.configure("Table.TFrame", background=color1)

    # region frame

    right_frame = Frame(master=form, height=650, width=300, bg=color2)
    right_frame.pack(side=RIGHT, padx=(10, 25), pady=(25, 25))
    right_frame.propagate(False)

    title_frame = Frame(master=right_frame, height=50, width=420, bg=color3)
    title_frame.pack(side=TOP, padx=(10, 10), pady=(10, 0))
    title_frame.propagate(False)

    storage_frame = Frame(master=right_frame, height=400, width=420, bg=color3)
    storage_frame.pack(side=TOP, padx=(10, 10), pady=(10, 0))
    storage_frame.propagate(False)

    rbutton_frame = Frame(master=right_frame, height=250, width=420, bg=color3)
    rbutton_frame.pack(side=TOP, padx=(10, 10), pady=(10, 10))
    rbutton_frame.propagate(False)


    left_frame = Frame(master=form, height=650, width=1000, bg=color2)
    left_frame.pack(side=LEFT, padx=(25, 25), pady=(25, 25))
    left_frame.propagate(False)

    table_frame = Frame(master=left_frame, height=500, width=1000, bg=color3)
    table_frame.pack(side=TOP, padx=(10, 10), pady=(10, 10))
    table_frame.propagate(False)

    main_entry_frame = Frame(master=left_frame, height=200, width=1000, bg=color3)
    main_entry_frame.pack(side=TOP, padx=(10, 10), pady=(0, 10))
    main_entry_frame.propagate(False)

    #endregion
 
    #region button

    button = Button(
        rbutton_frame, 
        text="دفتر", 
        bg=color2, 
        fg="white", 
        font=("Dubai", 12),
        command= book_click,
        width=20)
    button.pack(pady=(30,8), padx=0)

    button = Button(
        rbutton_frame, 
        text="بدهی ها", 
        bg=color2, 
        fg="white", 
        font=("Dubai", 12), 
        command= debt_click,
        width=20)
    button.pack(padx=0)

    

    #region grid

    scrollbar_y = Scrollbar(master=table_frame, orient="vertical")
    scrollbar_y.pack(side=LEFT, fill=Y, pady=10, padx=(10,0))



    style = ttk.Style()
    style.configure("Alt.Treeview", rowheight=48, font=("Dubai", 14))  # فونت داده‌ها
    style.configure("Alt.Treeview.Heading", font=("Dubai", 15)) 
    table = Treeview(table_frame, show="headings", height=100, style="Alt.Treeview")
    


    table.pack(padx=(0,10), pady=10, fill=BOTH)

    scrollbar_y["command"] = table.yview
    table.tag_configure('evenrow', background='#f0f0f0')  # خاکستری روشن
    table.tag_configure('oddrow', background='#d0d0d0') 

    
    DATABASE_DIR = 'database'
    DATABASE_PATH = os.path.join(DATABASE_DIR, 'admin.db')
    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS storage (
        med BLOB NOT NULL,
        poranian INTEGER,
        toroski INTEGER,
        store INTEGER
    )
    ''')
    cursor.execute(f"""
        SELECT {database}, med
        FROM storage
    """)
    rows = cursor.fetchall()
    cursor.close()

    data = []

    for row in rows:
        
        data.append(row)  


    columns = ("تعداد", "دارو")


    style = ttk.Style()
    style.configure("Custom.Treeview", rowheight=48, font=("Dubai", 14))  # فونت داده‌ها
    style.configure("Custom.Treeview.Heading", font=("Dubai", 15)) 
    storage = Treeview(storage_frame, columns=columns, show="headings", height=10)
    style.map("Custom.Treeview",
          background=[('selected', 'white')],
          foreground=[('selected', 'black')])
    
    storage = Treeview(storage_frame, columns=columns, show="headings", height=10, style="Custom.Treeview")

    for col in columns:
        storage.heading(col, text=col)
        storage.column(col, width=130, anchor="center")

    for row in data:
        storage.insert("", END, values=row)

    storage.pack(padx=10, pady=10)

    #endregion


    form.mainloop() 

def main_form():

    #region database    

    dbs = [Path("database/poranian.db"),
        Path("database/toroski.db"),
        Path("database/admin.db")]

    if all(not p.exists() for p in dbs):

        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, 'admin.db')

        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()

        cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            username BLOB NOT NULL,
            password BLOB NOT NULL
        )
        ''')
        
        cursor.execute('''
        INSERT INTO users (username, password) VALUES (?, ?)
        ''', ('طرسکی/عرب', '1'))
        conn.commit()

        cursor.execute('''
        INSERT INTO users (username, password) VALUES (?, ?)
        ''', ('پورانیان', '1'))
        conn.commit()

        cursor.execute('''
        INSERT INTO users (username, password) VALUES (?, ?)
        ''', ('admin', '1'))
        conn.commit()


        conn.close()
        
        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, 'admin.db')

        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()

        cursor.execute('''
        CREATE TABLE IF NOT EXISTS storage (
            med BLOB NOT NULL,
            poranian INTEGER,
            toroski INTEGER,
            store INTEGER
        )
        ''')
        
        cursor.execute('''
        INSERT INTO storage (med, poranian, toroski, store) VALUES (?, ?, ?, ?)
        ''', ('متادون5',0 ,0 ,0))
        conn.commit()

        cursor.execute('''
        INSERT INTO storage (med, poranian, toroski, store) VALUES (?, ?, ?, ?)
        ''', ('متادون20',0 ,0 ,0))
        conn.commit()

        cursor.execute('''
        INSERT INTO storage (med, poranian, toroski, store) VALUES (?, ?, ?, ?)
        ''', ('متادون40',0 ,0 ,0))
        conn.commit()

        cursor.execute('''
        INSERT INTO storage (med, poranian, toroski, store) VALUES (?, ?, ?, ?)
        ''', ('شربت متادون',0 ,0 ,0))
        conn.commit()

        cursor.execute('''
        INSERT INTO storage (med, poranian, toroski, store) VALUES (?, ?, ?, ?)
        ''', ('اپیوم',0 ,0 ,0))
        conn.commit()

        cursor.execute('''
        INSERT INTO storage (med, poranian, toroski, store) VALUES (?, ?, ?, ?)
        ''', ('B2',0 ,0 ,0))
        conn.commit()

        cursor.execute('''
        INSERT INTO storage (med, poranian, toroski, store) VALUES (?, ?, ?, ?)
        ''', ('B0.4',0 ,0 ,0))
        conn.commit()
        conn.close()

        #endregion


    def check_user(user, password):
      
        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, 'admin.db')
        connection = sqlite3.connect(DATABASE_PATH)
        cursor = connection.cursor()

     
        cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", (user, password))
        
        results = cursor.fetchall()

        connection.close()

        return results
 
    def on_click_enter():

        user_val = name_entry.get()
        pass_val = pass_var.get()

        results = check_user(user_val, pass_val)

        if results:
            main_form.quit()
            main_form.destroy()
            if user_val == 'طرسکی/عرب':
                enter_form(database = 'toroski', color1 = "#b7c9b9", color2 = '#3d5f3e', color3 = "#769c7d")

            elif user_val == 'پورانیان':
                enter_form(database = 'poranian', color1 = "#e8ddef", color2 = "#6d3481", color3 = "#a469bd")

            elif user_val == "admin":
                admin_form(database = 'admin', color1 = "#9ecae3", color2 = '#154773', color3 = "#4e8bb8")

        else:
            msg.showinfo("Error", "!رمز اشتباه است")

        pass_var.set('')

    def exit_btn_onclick():
        main_form.quit()
        main_form.destroy()


    main_form = Tk()

    # region config
    main_form.title("SepidehS3")

    form_width = 400
    form_height = 260
    left_pad = (main_form.winfo_screenwidth()//2) - (form_width//2)
    top_pad = (main_form.winfo_screenheight()//2) - (form_height//2)
    main_form.geometry(f"{form_width}x{form_height}+{left_pad}+{top_pad}")
    main_form.configure(bg="#e1d4c5")
    main_form.overrideredirect(True)
    #endregion

    DATABASE_DIR = 'database'
    DATABASE_PATH = os.path.join(DATABASE_DIR, 'admin.db')
    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        username BLOB NOT NULL,
        password BLOB NOT NULL
    )
    ''')
    cursor.execute(f'SELECT username FROM users')
    rows = cursor.fetchall()

    data=[]


    for row in rows:
        data.append(row)   

    user_var = StringVar()
    pass_var = StringVar()

    # region frame
    

    body = Frame(
        master=main_form,
        bg="#e1d4c5"
    )
    body.pack(fill=BOTH, expand=True, padx=10, pady=10)
    body.propagate(False)

    user_frame = Frame(
        master = body, 
        height=30,
        bg='#e1d4c5',
        
        
    )
    user_frame.pack(fill=X, expand=True, padx=10, pady=(40,0), side=TOP)
    user_frame.propagate(False)

    pass_frame = Frame(
        master = body, 
        height=30,
        bg='#e1d4c5'
    )
    pass_frame.pack(fill=X, expand=True, padx=10, pady=(0,5), side=TOP)
    pass_frame.propagate(False)


    # endregion

    #region Label



    Label(
        master=user_frame,
        text="نام كاربری",
        font=("Dubai", 10,'bold'),
        bg= '#e1d4c5',
        compound=LEFT,
    ).pack(side=RIGHT, padx=(15,50))

    Label(
        master=pass_frame,
        text="رمز عبور",
        font=("Dubai", 10, 'bold'),
        bg= '#e1d4c5',
        compound=LEFT,

    ).pack(side=RIGHT, padx=(20,50))

    # endregion


    user_var = StringVar()
    pass_var = StringVar()

    #region Entry

    name_entry= StringVar(value="")
    combo = Combobox(
        user_frame, 
        values=data, 
        state="readonly", 
        justify='center',
        style="Centered.TCombobox",
        textvariable=name_entry,
        font=("Dubai", 12),
        width=100
        ) 
    combo.current(0)  
    combo.pack(fill=BOTH, expand=True, padx=(60,0))
    name_entry.set('')


    pass_entry= Entry(
        master=pass_frame,
        width=100,
        justify=RIGHT,
        textvariable=pass_var
    )
    pass_entry.pack(fill=BOTH, expand=True, padx=(60,0) )



    #endregion

    #region enter

    Button(
        master=body,
        text='ورود',
        bg='#b8a696', 
        fg="black", 
        font=("Dubai", 10, 'bold'),
        command=on_click_enter,
        width=10
    ).pack(side=TOP, padx=6, pady=(10,10))


    #endregion


    Button(
        master=body,
        text='خروج',
        bg='#b8a696', 
        fg="black", 
        font=("Dubai", 8, 'bold'),
        command=exit_btn_onclick,
        width=6
    ).pack(side=BOTTOM, padx=(0,320), pady=1)

    main_form.mainloop()

def start():
    
    main_form()
