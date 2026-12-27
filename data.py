import sqlite3
from datetime import datetime
from werkzeug.security import generate_password_hash

from config import DB_PATH

connect = sqlite3.connect(DB_PATH, check_same_thread=False)
cursor = connect.cursor()

# TODO: Запихать все в классы

cursor.execute(
    """CREATE TABLE IF NOT EXISTS profession(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    profession VARCHAR(30) NOT NULL
    )"""
)

cursor.execute("""CREATE TABLE IF NOT EXISTS employees(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name VARCHAR(130) NOT NULL,
            phone VARCHAR(12),
            experience DECIMAL(10, 2),
            profession INTEGER,
            FOREIGN KEY(profession) REFERENCES profession (id)
               )""")

cursor.execute("""CREATE TABLE IF NOT EXISTS type_object(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(50)
               )""")

cursor.execute("""CREATE TABLE IF NOT EXISTS object(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(30),
            description TEXT,
            employ INTEGER, 
            price FLOAT,
            type INTEGER,
            FOREIGN KEY(employ) REFERENCES employees (id),
            FOREIGN KEY(type) REFERENCES type_object (id)
               )""")


connect.commit()

def getprofessions():
    cursor.execute('select * from profession')
    return cursor.fetchall()

def createprofession(profession):
    cursor.execute('insert into profession(profession) values(?)', [profession])
    connect.commit()

def createstaff(name, phone, profession, experience):
    cursor.execute('insert into employees (full_name,phone,profession,experience) values(?,?,?,?)',[name,phone,profession,experience])
    connect.commit()

def getemployees():
    cursor.execute('select * from employees')
    return cursor.fetchall() 

def gettype_object():
    cursor.execute('select * from type_object')
    return cursor.fetchall()

def createtype(type_object):
    cursor.execute('insert into type_object(name) values(?)', [type_object])
    connect.commit()

def createobject(name, description, employe, type, price):
    cursor.execute('insert into object (name,description,employ,type, price) values(?,?,?,?,?)',[name,description,employe,type, price])
    connect.commit()

def getobjects():
    cursor.execute('select * from object')
    return cursor.fetchall()

def get_object(iid):
    # (1, 'Дом', 'Уютный', 2, 1000000.0, 2, 1)
    cursor.execute(
        "SELECT * from object WHERE id = ?",
        (iid,)
    )

    return cursor.fetchone()

def gethome():
    cursor.execute('select * from object, type_object where type_object.name = "Дом" and type_object.id = object.type')
    return cursor.fetchall()

def getgarages():
    cursor.execute('select * from object, type_object where type_object.name = "Гараж" and type_object.id = object.type')
    return cursor.fetchall()

def getapartament():
    cursor.execute('select * from object, type_object where type_object.name = "Квартира" and type_object.id = object.type')
    return cursor.fetchall()

def getplot():
    cursor.execute('select * from object, type_object where type_object.name = "Участок" and type_object.id = object.type')
    return cursor.fetchall()

def getother():
    cursor.execute('select * from object, type_object where type_object.name != "Участок" and type_object.name != "Квартира" and type_object.name != "Гараж" and type_object.name != "Дом" and type_object.id = object.type ')
    return cursor.fetchall()

def getbyfiltr(text, employee, duration, type, min_price, max_price):
    conditions = []
    params = []

    if text:
        conditions.append("(name LIKE ? OR description LIKE ?)")
        params.append(f'%{text}%')
        params.append(f'%{text}%')
    if employee:
        conditions.append("employ = ?")
        params.append(employee)
    if type:
        conditions.append("type = ?")
        params.append(type)
    if duration:
        conditions.append("duration = ?")
        params.append(duration)
    if min_price:
        conditions.append("price >= ?")
        params.append(min_price)
    if max_price:
        conditions.append("price <= ?")
        params.append(max_price)

    query = "SELECT * FROM object"
    if conditions:
        query += " WHERE " + " AND ".join(conditions)

    cursor.execute(query, params)
    return cursor.fetchall()


def userbylogin(username):
    result = cursor.execute('select * from user where login = ?', (username,)).fetchall()
    if result: 
        return result[0]
    return[]

def userbyregister(login, password, role):
    password = generate_password_hash(password)
    avatar = 'static/avatarus/жиробасарс.jpg'
    cursor.execute('insert into user values (NULL, ?, ?, ?, ?)',(login, role, password, avatar))
    connect.commit()

def changepasswordnosti(login, password):
    password = generate_password_hash(password)
    cursor.execute('update user set password = ? where login = ?', (password, login))
    connect.commit()

def changeavatar(login, avatar):
    cursor.execute('update user set avatar = ? where login = ?', (avatar, login))
    connect.commit()

def getAvataras(login):
    img = cursor.execute('select avatar from user where login = ?',(login,))
    return '../'+ img.fetchone()[0].replace('\\','/')

def helpwrite(login, topic, message, name):
    date = str(datetime.now())
    status = 'new'
    cursor.execute('insert into heilpodd values (NULL, ?, ?, ?, ?, ?, ?)', (topic,message,name,login,status,date))
    connect.commit()

def gettikets():
    result = cursor.execute('select * from heilpodd').fetchall()
    return result

def add_message(tiketID, user, text):
    date = str(datetime.now())
    cursor.execute('insert into messages values (NULL, ?, ?, ?, ?)', (tiketID,user,text,date))
    connect.commit()

def get_message(tiketID):
    message = cursor.execute('select * from messages where tiketID = ?',(tiketID,))
    return message.fetchall()
