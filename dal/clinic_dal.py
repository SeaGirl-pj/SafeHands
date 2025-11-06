import sqlite3
from tkinter import Tk, Label, Entry, Button, messagebox
from bl.clinic_bl import AddDay, DeleteDay, AddDept, DeleteDept,EditDay ,AddSettel, AddPattient, DeletePattient,EditUser ,DeleteSettel, AddDeliveryDay, DeleteDeliveryDay, AddDelivery, DeleteDelivery
from tkinter.messagebox import showerror, showinfo
import tkinter.messagebox as msg
import os
import threading


class CheckAddDay:

    def __init__(self, date, cash, pose, database):
        self.date = date
        self.cash = cash
        self.pose = pose
        self.database = database

        self.setup_database()
        self.check()

    def setup_database(self):

        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, f'{self.database}.db')
        connection = sqlite3.connect(DATABASE_PATH)

        cursor = connection.cursor()

        cursor.execute('''
        CREATE TABLE IF NOT EXISTS day (
            date BLOB NOT NULL,
            cash INTEGER,
            pose INTEGER
        )
        ''')

        cursor.close()

    def check(self):

        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, f'{self.database}.db')
        connection = sqlite3.connect(DATABASE_PATH)
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM day WHERE date = ?", (self.date,))
        rows = cursor.fetchall()
        connection.close()

        if rows:
            messagebox.showerror("Error", "این روز وجود دارد")
        
        elif len(self.date)!=10:
            messagebox.showerror("Error",'تاریخ را درست وارد کنید\nروز دو رقمی\nماه دو رقمی\nسال چهار رقمی')

        else:
            AddDay(date = self.date, cash=self.cash, pose=self.pose, database= self.database)

class CheckDeleteDay:
    def __init__(self,number, date, cash, pose, database):
        self.number = number
        self.date = date
        self.cash = cash
        self.pose = pose
        self.database = database

        self.check()

    def check(self):

        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, f'{self.database}.db')
        connection = sqlite3.connect(DATABASE_PATH)
        cursor = connection.cursor()
        cursor.execute(f'''
        CREATE TABLE IF NOT EXISTS "{self.date}" (
            name BLOB NOT NULL,  
            med BLOB NOT NULL,
            amount INTEGER,
            cash INTEGER,
            pose_cash BLOB NOT NULL
        )
        ''')
        cursor.execute(f'SELECT * FROM "{self.date}"')
        rows = cursor.fetchall()
        connection.close()

        if len(rows) == 0:

            message = ('آیا مطمئن هستید میخواهید این روز همراه با تمامی بیمارانش را پاک کنید؟؟')
            confirm = msg.askyesno(title='Confirmation', message=message)
            if confirm:
                DeleteDay(date=self.date , cash=self.cash, pose = self.pose, database= self.database)

        else:
            messagebox.showerror("Error", "!اول بیمار ها را پاک کنید")


class CheckEditDay:
    def __init__(self, new_date,old_date, database):
        self.new_date = new_date
        self.old_date = old_date
        self.database = database

        self.result = self.check()

    def check(self):

        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, f'{self.database}.db')
        connection = sqlite3.connect(DATABASE_PATH)
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM day WHERE date = ?", (self.new_date,))
        rows = cursor.fetchall()
        connection.close()

        flag = True

        if self.new_date != self.old_date:

            if rows:
                messagebox.showerror("Error", "این روز وجود دارد")
                flag = False

        elif self.new_date == self.old_date:
            pass
        
        elif len(self.date)!=10:
            flag = False
            messagebox.showerror("Error",'تاریخ را درست وارد کنید\nروز دو رقمی\nماه دو رقمی\nسال چهار رقمی')

        if flag:
            message = (f'آیا میخواهید روز {self.old_date} را به روز {self.new_date} تغییر دهید؟')
            confirm = msg.askyesno(title='Confirmation', message=message)
            if confirm:
                EditDay(new_date=self.new_date , old_date=self.old_date, database= self.database)

        return flag

class CheckAddDept:
    def __init__(self, name, cash,  database):
        self.name = name
        self.cash = cash
        self.database = database



        self.setup_database()
        self.check()

    def setup_database(self):

        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, f'{self.database}.db')
        connection = sqlite3.connect(DATABASE_PATH)

        cursor = connection.cursor()

        cursor.execute('''
        CREATE TABLE IF NOT EXISTS dept (
            name BLOB NOT NULL,
            cash INTEGER
        )
        ''')

        cursor.close()

    def check(self):


        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, f'{self.database}.db')
        connection = sqlite3.connect(DATABASE_PATH)
        cursor = connection.cursor() 

        cursor.execute("SELECT * FROM dept WHERE name = ?", (self.name,))
        rows = cursor.fetchall()
        connection.close()

        if rows:
            messagebox.showerror("Error", "این بیمار وجود دارد")
        

        else:
            AddDept(name = self.name, cash=self.cash, database= self.database)

class CheckDeleteDept:
    def __init__(self,number, name, cash, database):
        self.number = number
        self.name = name
        self.cash = cash
        self.database = database

        self.check()

    def check(self):

        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, f'{self.database}.db')
        connection = sqlite3.connect(DATABASE_PATH)
        cursor = connection.cursor()
        cursor.execute(f'''
        CREATE TABLE IF NOT EXISTS {self.name} (
            date BLOB NOT NULL,  
            cash INTEGER
        )
        ''')
        cursor.execute(f'SELECT * FROM {self.name}')
        rows = cursor.fetchall()

        connection.close()

        if len(rows) == 0:

            message = ('آیا مطمئن هستید میخواهید این روز را پاک کنید؟')
            confirm = msg.askyesno(title='Confirmation', message=message)
            if confirm:
                DeleteDept(name=self.name , cash=self.cash ,database= self.database)

        else:
            messagebox.showerror("Error", "!اول تسویه های این بیمار را پاک کنید")

class CheckAddSettel:
    def __init__(self,date, name, cash,  database):
        self.date = date
        self.name = name
        self.cash = cash
        self.database = database



        self.setup_database()
        self.result = self.check()

    def setup_database(self):

        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, f'{self.database}.db')
        connection = sqlite3.connect(DATABASE_PATH)

        cursor = connection.cursor()

        cursor.execute(f'''
        CREATE TABLE IF NOT EXISTS {self.name} (
            date BLOB NOT NULL,
            cash BLOB NOT NULL
        )
        ''')

        cursor.close()

    def check(self):


        cash_int = str(self.cash).replace(",", "").strip()
        cash_int = cash_int.replace("−", "-").replace("–", "-").replace("—", "-")
        cash_int = cash_int.replace("+", "")
        
        flag = True

        try:
            cash_int = int(cash_int)
            AddSettel(date= self.date, name = self.name, cash=self.cash, database= self.database)
        except ValueError:
            flag  = False
            messagebox.showerror("Error", '!مبلغ را به عدد وارد کنید')

        return flag
                    
class CheckDeleteSettel:
    def __init__(self, name, date, cash, database):
        self.date = date
        self.cash = cash
        self.database = database
        self.name = name

        self.check()

    def check(self):

        message = ('آیا مطمئن هستید میخواهید این روز را پاک کنید؟')
        confirm = msg.askyesno(title='Confirmation', message=message)
        if confirm:
            DeleteSettel(name = self.name, date=self.date , cash=self.cash ,database= self.database)

class CheckAddPattient:
    def __init__(self,date, name,med, amount, cash, pose_cash,  database):
        self.date = date
        self.name = name
        self.cash = cash
        self.database = database
        self.pose_cash = pose_cash
        self.med = med
        self.amount = amount



        self.setup_database()
        self.result = self.check()

    def setup_database(self):

        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, f'{self.database}.db')
        connection = sqlite3.connect(DATABASE_PATH)

        cursor = connection.cursor()

        cursor.execute(f'''
        CREATE TABLE IF NOT EXISTS "{self.date}" (
            name BLOB NOT NULL,  
                med BLOB NOT NULL,
                amount INTEGER,
                cash INTEGER,
                pose_cash BLOB NOT NULL
        )
        ''')

        cursor.close()

    def check(self):

        flag = True

        cash_int = str(self.cash).replace(",", "").strip()
        cash_int = cash_int.replace("−", "-").replace("–", "-").replace("—", "-")
        cash_int = cash_int.replace("+", "")

        if cash_int =='':
            self.cash = 0
            cash_int = 0
            self.pose_cash = ''

        
        

        if self.med != 'تسویه' and self.med != 'ظرف' and self.med!='تشکیل پرونده':

            DATABASE_DIR = 'database'
            DATABASE_PATH = os.path.join(DATABASE_DIR, 'admin.db')
            conn = sqlite3.connect(DATABASE_PATH)
            cursor = conn.cursor()

            cursor.execute(f'''
            SELECT {self.database} FROM storage WHERE med = ? 
            ''',  (self.med,))

            total = int(cursor.fetchone()[0])
                

            amount = int(self.amount)



            conn.commit()
            conn.close()


            if total<amount:
                flag = False
                messagebox.showerror("Error", "!موجودی کافی نمی باشد")

        if self.med == '':
            flag = False
            messagebox.showerror("Error", "!دارو را انتخاب کنید")


        elif self.cash != '0' and self.pose_cash =='':
            flag = False
            messagebox.showerror("Error", '!نقدی یا پوز را انتخاب کنید')



        
        try:
            if self.amount == '_____':
                pass
            else:
                a = int(self.amount)
            
            
            cash_int = int(cash_int)
        except ValueError:
            flag = False
            messagebox.showerror("Error", '!مبلغ را به عدد وارد کنید')

        if flag:
            AddPattient(date = self.date, name = self.name, med = self.med, amount = self.amount , cash = self.cash, pose_cash = self.pose_cash, database= self.database)


        return flag

class CheckDeletePattient:
    def __init__(self,date, name,med, amount, cash, pose_cash,  database):
        self.date = date
        self.name = name
        self.cash = cash
        self.database = database
        self.pose_cash = pose_cash
        self.med = med
        self.amount = amount

        self.check()

    def check(self):

        message = ('آیا مطمئن هستید میخواهید این بیمار را پاک کنید؟')
        confirm = msg.askyesno(title='Confirmation', message=message)
        if confirm:
            DeletePattient(date = self.date, name = self.name, med = self.med, amount = self.amount , cash = self.cash, pose_cash = self.pose_cash, database= self.database)

class CheckAdddDeliveryDay:

    def __init__(self, name, date):
        self.date = date
        self.name = name

        self.setup_database()
        self.check()

    def setup_database(self):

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

        cursor.close()

    def check(self):
        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, 'admin.db')
        connection = sqlite3.connect(DATABASE_PATH)
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM delivery_day WHERE user = ? AND date = ?", (self.name, self.date))
        rows = cursor.fetchall()
        connection.close()

        if rows:
            messagebox.showerror("Error", "این روز وجود دارد")


        elif self.name not in ('طرسکی/عرب', 'پورانیان', 'انبار اصلی'):

            messagebox.showerror("Error", "!!تحویل گیرنده را انتخاب کنید")

        
        else:
            AddDeliveryDay(name = self.name, date=self.date)

class CheckDeleteDeliveryDay:

    def __init__(self,name, date):
        self.name = name
        self.date = date

        self.check()

    def check(self):

        id_title= f'{self.name}-{self.date}'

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

        if len(rows) == 0:
        

            message = ('آیا مطمئن هستید میخواهید این روز را پاک کنید؟')
            confirm = msg.askyesno(title='Confirmation', message=message)
            if confirm:
                DeleteDeliveryDay(name=self.name , date=self.date )

        else:
            messagebox.showerror("Error", "!اول تحویلی ها را پاک کنید")

class CheckAddDelivery:

    def __init__(self,title, name, med, amount):
        self.name = name
        self.title = title
        self.med = med
        self.amount = amount

        self.check()

    def check(self):

        if self.amount == '' and self.med == '':

            messagebox.showerror("Error", "لطفا اینتری ها را پر کنید")
        else:
            AddDelivery(name = self.name, title = self.title , med = self.med, amount= self.amount)

class CheckDeleteDelivery:

    def __init__(self,title, name, med, amount):
        self.name = name
        self.title = title
        self.med = med
        self.amount = amount

        self.check()

    def check(self):

        DeleteDelivery(name = self.name, title = self.title , med = self.med, amount= self.amount)

class CheckEditUser:
    def __init__(self, password,user, database):
        self.password = password
        self.user = user
        self.database = database

        self.result = self.check()

    def check(self):

        
        flag = True


        if self.password == '':
            flag = False
            messagebox.showerror("Error",'!!پسورد جدید را وارد کنید')

        if flag:
            message = ('پسورد رو عوض کنم؟')
            confirm = msg.askyesno(title='Confirmation', message=message)
            if confirm:
                EditUser(password = self.password ,user = self.user, database= self.database)

        return flag