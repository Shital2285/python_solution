import pymysql
def get_db_Info(ABC):
    try:
        db_conn=pymysql.connect(host="localhost",user="root",password="root123",database="ABC")
        return db_conn
    except ConnectionError:
         print("database not found")
def get_db_Info():
    conn=get_db_Info("student6")
    query="select*from student6"
    comm_channel=conn.cursor()
    comm_channel.excute(query)
    result=comm_channel.fetchall()
    print(result)
get_db_Info()

