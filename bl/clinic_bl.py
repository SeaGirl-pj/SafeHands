import re, sqlite3
from tkinter import Tk, Label, Entry, Button, messagebox
import os
import threading

DATABASE_DIR = 'database'

class AddDay:

    def __init__ (self, date, cash, pose, database):
        self.date = date
        self.cash = cash
        self.pose = pose
        self.database = database

        self.save_to_database()


    def save_to_database(self):

        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, f'{self.database}.db')

        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
     
        cursor.execute('''
        INSERT INTO day (date, cash, pose) VALUES (?, ?, ?)
        ''', (self.date, self.cash, self.pose))
        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "!روز جدید اضافه شد")

class DeleteDay:
    def __init__ (self, date, cash, pose, database):
        self.date = date
        self.cash = cash
        self.pose = pose
        self.database = database
        
        self.delete_row_database()


    def delete_row_database(self):

        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, f'{self.database}.db')

        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
     
        cursor.execute('''
        DELETE FROM day WHERE date = ? AND cash = ? AND pose = ? 
        ''', (self.date, self.cash, self.pose))

        cursor.execute(f'DROP TABLE IF EXISTS "{self.date}";')

        conn.commit()
        conn.close()

class EditDay:

    def __init__ (self, new_date, old_date,  database):
        self.new_date = new_date
        self.old_date = old_date
        self.database = database

        self.edit_database()


    def edit_database(self):

        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, f'{self.database}.db')

        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()

        cursor.execute(f'ALTER TABLE "{self.old_date}" RENAME TO "{self.new_date}"')
     
        cursor.execute(f'''
        UPDATE day SET date = ? WHERE date = ?
        ''', (self.new_date, self.old_date))


        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "!روز ویرایش شد")

class AddDept:

    def __init__ (self, name, cash,  database):
        self.name = name
        self.cash = cash
        self.database = database

        self.save_to_database()


    def save_to_database(self):

        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, f'{self.database}.db')

        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
     
        cursor.execute('''
        INSERT INTO dept (name, cash) VALUES (?, ?)
        ''', (self.name, self.cash))
        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "!بیمار جدید اضافه شد")

class DeleteDept:
    def __init__ (self, name, cash, database):
        self.name = name
        self.cash = cash
        self.database = database
        
        self.delete_row_database()


    def delete_row_database(self):

        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, f'{self.database}.db')

        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()

        cursor.execute(f'''
            DELETE FROM dept
            WHERE rowid = (
            SELECT rowid FROM dept
            WHERE name = ? AND cash = ?  
            LIMIT 1
            )
        ''', (self.name, self.cash))

        cursor.execute(f'DROP TABLE IF EXISTS "{self.name}";')
     
        conn.commit()
        conn.close()

class AddSettel:

    def __init__ (self,date, name, cash,  database):
        self.date = date
        self.name = name
        self.cash = cash
        self.database = database

        self.save_to_database()
        self.sum_dept()

    


    def save_to_database(self):

        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, f'{self.database}.db')

        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
     
        cursor.execute(f'''
        INSERT INTO {self.name} (date, cash) VALUES ( ?, ?)
        ''', (self.date , self.cash))
        conn.commit()
        conn.close()

        

    
    def sum_dept(self):
        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, f'{self.database}.db')
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()

        cursor.execute('''
        SELECT cash FROM dept WHERE name = ? 
        ''',  (self.name,))

        total = int(str(cursor.fetchone()[0]).replace(",", "").strip())
            

        money = int(str(self.cash).replace(",", "").strip())

        sum_ = total - money
        sum_ = f'{sum_: ,}'

        

        cursor.execute('''
        UPDATE dept SET cash = ? WHERE name = ?
        ''', (sum_, self.name))
        conn.commit()
        conn.close()
        
class DeleteSettel:
    def __init__ (self, name,date, cash, database):
        self.name = name
        self.date = date
        self.cash = cash
        self.database = database
        
        self.delete_row_database()
        self.sum_dept()


    def delete_row_database(self):

        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, f'{self.database}.db')

        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()

    
     
        cursor.execute(f'''
            DELETE FROM {self.name} 
            WHERE rowid = (
            SELECT rowid FROM {self.name} 
            WHERE date = ? AND cash = ?      
            LIMIT 1
            )
        ''', (self.date, self.cash))
        conn.commit()
        conn.close()


    def sum_dept(self):
        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, f'{self.database}.db')
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()

        cursor.execute('''
        SELECT cash FROM dept WHERE name = ? 
        ''',  (self.name,))

        total = int(str(cursor.fetchone()[0]).replace(",", "").strip())
            

        money = int(str(self.cash).replace(",", "").strip())

        sum_ = total + money
        sum_ = f'{sum_: ,}'

        

        cursor.execute('''
        UPDATE dept SET cash = ? WHERE name = ?
        ''', (sum_, self.name))
        conn.commit()
        conn.close()

class AddPattient:

    def __init__ (self,date, name, med, amount, cash, pose_cash, database):
        self.date = date
        self.name = name
        self.cash = cash
        self.database = database
        self.pose_cash = pose_cash
        self.med = med
        self.amount = amount

        self.save_to_database()
        self.sum_dept()

    


    def save_to_database(self):

        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, f'{self.database}.db')

        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
     
        cursor.execute(f'''
        INSERT INTO "{self.date}" (name, med, amount, cash, pose_cash) VALUES ( ?, ?, ?, ?, ?)
        ''', (self.name , self.med, self.amount, self.cash, self.pose_cash))
        conn.commit()
        conn.close()

        

    
    def sum_dept(self):

        name_med = str(self.med).replace(" ", "_").strip()
        


        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, 'admin.db')
        connection = sqlite3.connect(DATABASE_PATH)

        cursor = connection.cursor()

        cursor.execute(f'''
        CREATE TABLE IF NOT EXISTS "{name_med}" (
            date BLOB NOT NULL,  
            amount INTEGER,
            money INTEGER
            
        )
        ''')
        cursor.execute(f"""
            SELECT date , amount, money
            FROM "{name_med}"
            ORDER BY CAST(date AS TEXT) ASC;   
        """)
        rows = cursor.fetchall()
        f = True
        for row in rows:
            if row[0] == self.date:

                new_money = int(str(self.cash).replace(",", "").strip())
                old_money = int(str(row[2]).replace(",", "").strip())

                old_amount = row[1]
                a = old_amount


                if self.amount != '_____':
                    old_amount = int(row[1])
                    new_amount = int(self.amount)
                    a = new_amount + old_amount

                b = old_money + new_money
                b = f'{b: ,}'

                cursor.execute(f'''
                UPDATE "{name_med}" SET amount = ?  WHERE date = ?
                ''', (a, self.date))
                connection.commit()

                cursor.execute(f'''
                UPDATE "{name_med}" SET  money = ? WHERE date = ?
                ''', (b, self.date))
                connection.commit()
                f = False

        if f:
            cursor.execute(f'''
            INSERT INTO "{name_med}" (date, amount, money) VALUES ( ?, ?, ?)
            ''', (self.date ,self.amount, self.cash))
            connection.commit()

        


        cursor.close()

        if self.pose_cash != '':


            DATABASE_DIR = 'database'
            DATABASE_PATH = os.path.join(DATABASE_DIR, f'{self.database}.db')
            conn = sqlite3.connect(DATABASE_PATH)
            cursor = conn.cursor()

            if self.pose_cash == 'نقد':
                a = 'cash'
            elif self.pose_cash == 'پوز':
                a = 'pose'
        
            cursor.execute(f'''
            SELECT {a} FROM day WHERE date = ? 
            ''',  (self.date,))

            total = int(str(cursor.fetchone()[0]).replace(",", "").strip())
                

            money = int(str(self.cash).replace(",", "").strip())

            sum_ = total + money
            sum_ = f'{sum_: ,}'

            

            cursor.execute(f'''
            UPDATE day SET {a} = ? WHERE date = ?
            ''', (sum_, self.date))
            conn.commit()
            conn.close()

        if self.med != 'تشکیل پرونده' and self.med != 'تسویه' and self.med != 'ظرف':


            DATABASE_DIR = 'database'
            DATABASE_PATH = os.path.join(DATABASE_DIR, 'admin.db')
            conn = sqlite3.connect(DATABASE_PATH)
            cursor = conn.cursor()

            cursor.execute(f'''
            SELECT {self.database} FROM storage WHERE med = ? 
            ''',  (self.med,))

            total = int(cursor.fetchone()[0])
                

            amount = int(self.amount)

            sum_ = total - amount



        
            cursor.execute(f'''
            UPDATE storage SET {self.database} = ? WHERE med = ?
            ''', (sum_, self.med))
            conn.commit()
            conn.close()

class DeletePattient:
    def __init__ (self,date, name, med, amount, cash, pose_cash, database):
        self.date = date
        self.name = name
        self.cash = cash
        self.database = database
        self.pose_cash = pose_cash
        self.med = med
        self.amount = amount
        
        self.delete_row_database()
        self.sum_dept()


    def delete_row_database(self):

        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, f'{self.database}.db')

        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
  
        cursor.execute(f'''
            DELETE FROM "{self.date}" 
            WHERE rowid = (
            SELECT rowid FROM "{self.date}"
            WHERE name = ? AND med = ? AND amount = ? AND cash = ? AND pose_cash = ? 
            LIMIT 1
            )
        ''', (self.name, self.med, self.amount, self.cash, self.pose_cash))
    
        conn.commit()
        conn.close()


    def sum_dept(self):

        name_med = str(self.med).replace(" ", "_").strip()
        


        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, 'admin.db')
        connection = sqlite3.connect(DATABASE_PATH)

        cursor = connection.cursor()

        cursor.execute(f'''
        CREATE TABLE IF NOT EXISTS "{name_med}" (
            date BLOB NOT NULL,  
            amount INTEGER,
            money INTEGER
            
        )
        ''')
        cursor.execute(f"""
            SELECT date , amount, money
            FROM "{name_med}"
            ORDER BY CAST(date AS TEXT) ASC;   
        """)
        rows = cursor.fetchall()
        f = True
        for row in rows:
            if row[0] == self.date:

                new_money = int(str(self.cash).replace(",", "").strip())
                old_money = int(str(row[2]).replace(",", "").strip())

                old_amount = row[1]
                a = old_amount


                if self.amount != '_____':
                    old_amount = int(row[1])
                    new_amount = int(self.amount)
                    a = old_amount - new_amount

                b = old_money - new_money
                b = f'{b: ,}'

                cursor.execute(f'''
                UPDATE "{name_med}" SET amount = ?  WHERE date = ?
                ''', (a, self.date))
                connection.commit()

                cursor.execute(f'''
                UPDATE "{name_med}" SET  money = ? WHERE date = ?
                ''', (b, self.date))
                connection.commit()
        connection.close()

  
        if self.pose_cash != '':      

            DATABASE_DIR = 'database'
            DATABASE_PATH = os.path.join(DATABASE_DIR, f'{self.database}.db')
            conn = sqlite3.connect(DATABASE_PATH)
            cursor = conn.cursor()

            if self.pose_cash == 'نقد':
                a = 'cash'
            elif self.pose_cash == 'پوز':
                a = 'pose'
        
            cursor.execute(f'''
            SELECT {a} FROM day WHERE date = ? 
            ''',  (self.date,))

            total = int(str(cursor.fetchone()[0]).replace(",", "").strip())
                

            money = int(str(self.cash).replace(",", "").strip())

            sum_ = total - money
            sum_ = f'{sum_: ,}'

            

            cursor.execute(f'''
            UPDATE day SET {a} = ? WHERE date = ?
            ''', (sum_, self.date))
            conn.commit()
            conn.close()

        if self.med != 'تشکیل پرونده' and self.med != 'تسویه' and self.med != 'ظرف':
            DATABASE_DIR = 'database'
            DATABASE_PATH = os.path.join(DATABASE_DIR, 'admin.db')
            conn = sqlite3.connect(DATABASE_PATH)
            cursor = conn.cursor()

            cursor.execute(f'''
            SELECT {self.database} FROM storage WHERE med = ? 
            ''',  (self.med,))

            total = int(cursor.fetchone()[0])
                

            amount = int(self.amount)

            sum_ = total + amount



        
            cursor.execute(f'''
            UPDATE storage SET {self.database} = ? WHERE med = ?
            ''', (sum_, self.med))
            conn.commit()
            conn.close()

class AddDeliveryDay:

    def __init__ (self, name, date):
        self.name = name
        self.date = date

        self.save_to_database()


    def save_to_database(self):

        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, 'admin.db')

        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
     
        cursor.execute('''
        INSERT INTO delivery_day (user, date) VALUES (?, ?)
        ''', (self.name, self.date))
        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "!تحویل گیرنده اضافه شد")

class DeleteDeliveryDay:
    def __init__ (self, name, date):
        self.name = name
        self.date = date
        
        self.delete_row_database()


    def delete_row_database(self):

        id_title= f'{self.name}-{self.date}'

        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, 'admin.db')

        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
     
        cursor.execute('''
        DELETE FROM delivery_day WHERE user = ? AND date = ? 
        ''', (self.name, self.date))

        cursor.execute(f'DROP TABLE IF EXISTS "{id_title}";')

        conn.commit()
        conn.close()

class AddDelivery:

    def __init__ (self,name, title, med, amount):
        self.name = name
        self.title = title
        self.med = med
        self.amount = amount

        self.save_to_database()
        self.sum_med()


    def save_to_database(self):

        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, 'admin.db')

        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()

        cursor.execute(f'''
            CREATE TABLE IF NOT EXISTS '{self.title}' (
                med BLOB NOT NULL,  
                amount INTEGER
            )
            ''')
     
        cursor.execute(f'''
        INSERT INTO '{self.title}' (med, amount) VALUES (?, ?)
        ''', (self.med, self.amount))





        conn.commit()
        conn.close()


    def sum_med(self):
        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, 'admin.db')
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()

        if self.name == 'poranian' or self.name == 'toroski':
            cursor.execute(f'''
            SELECT store FROM storage WHERE med = ? 
            ''',  (self.med,))
            total = int(cursor.fetchone()[0])
            amount = int(self.amount)
            sum_ = total - amount

            cursor.execute(f'''
            UPDATE storage SET store = ? WHERE med = ?
            ''', (sum_, self.med))


        cursor.execute(f'''
        SELECT {self.name} FROM storage WHERE med = ? 
        ''',  (self.med,))

        total = int(cursor.fetchone()[0])
            

        amount = int(self.amount)

        sum_ = total + amount



     
        cursor.execute(f'''
        UPDATE storage SET {self.name} = ? WHERE med = ?
        ''', (sum_, self.med))
        conn.commit()
        conn.close()

class DeleteDelivery:
    def __init__ (self,name, title, med, amount):
        self.name = name
        self.title = title
        self.med = med
        self.amount = amount
        
        self.delete_row_database()
        self.sum_med()


    def delete_row_database(self):


        DATABASE_DIR = "database"
        DATABASE_PATH = os.path.join(DATABASE_DIR, "admin.db")

        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
     
        cursor.execute(f'''
            DELETE FROM "{self.title}"
            WHERE rowid = (
            SELECT rowid FROM "{self.title}"
            WHERE med = ? AND amount = ?   
            LIMIT 1
            )
        ''', (self.med, self.amount))
        conn.commit()
        conn.close()

    
    def sum_med(self):
        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, 'admin.db')
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()

        if self.name == 'poranian' or self.name == 'toroski':
            cursor.execute(f'''
            SELECT store FROM storage WHERE med = ? 
            ''',  (self.med,))
            total = int(cursor.fetchone()[0])
            amount = int(self.amount)
            sum_ = total + amount

            cursor.execute(f'''
            UPDATE storage SET store = ? WHERE med = ?
            ''', (sum_, self.med))


        cursor.execute(f'''
        SELECT {self.name} FROM storage WHERE med = ? 
        ''',  (self.med,))

        total = int(cursor.fetchone()[0])
            

        amount = int(self.amount)

        sum_ = total - amount



     
        cursor.execute(f'''
        UPDATE storage SET {self.name} = ? WHERE med = ?
        ''', (sum_, self.med))
        conn.commit()
        conn.close()

class EditUser:

    def __init__(self, password,user, database):
        self.password = password
        self.user = user
        self.database = database

        self.edit_database()


    def edit_database(self):

        DATABASE_DIR = 'database'
        DATABASE_PATH = os.path.join(DATABASE_DIR, f'admin.db')

        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()

        cursor.execute(f'''
        UPDATE users SET password = ? WHERE username = ?
        ''', (self.password, self.user))


        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "!!پسورد جدید ثبت شد")

