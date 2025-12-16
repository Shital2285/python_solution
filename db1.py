import pymysql
def get_db_info(name):
    try:
        db_conn=pymysql.connect(host="localhost",user="root",password="root123",database=name)
        return db_conn
    except ConnectionError:
        print("DB not found")
def get_Info():
    conn=get_db_info("college")
    query="select * from stud"
    comm_channel=conn.cursor()
    comm_channel.execute(query)
    result=comm_channel.fetchall()
    print(result)
get_Info()    

# import pymysql
# def get_db_info(name):

#     try:
#         db_conn=pymysql.connect(host="localhost",user="root",password="root123",database=name)
#         return get_db_info
#     except ConnectionError:  
#         print("db is not found") 
# def get_Info():
#     conn=get_db_info("college")
#     query="select *from  stud"
#     comm_channel=conn.cursor()
#     comm_channel.execute(query)
#     result=comm_channel.fetchall()
#     print(result)
# get_Info()           