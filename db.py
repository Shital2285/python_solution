import pymysql
def get_db_Info(name):
    try:
        db_conn=pymysql.connect(host="localhost",user="root",password="root123",database="abc")
        return db_conn
    except ConnectionError:
         print("database not found")
a=get_db_Info(abc)
print(a)