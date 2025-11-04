import pymysql
import math

math.pi

user,password,mobile = 'admin','admin','1234567890'
# 连接数据库
conn = pymysql.connect(host='mysql2.sqlpub.com',port=3307 , user='q05wd6fhh0c', password='ywEFWFYwoQ1tZZFq', db='test911')
curror = conn.cursor(cursor=pymysql.cursors.DictCursor)

# 执行sql语句
# 插入数据
# curror.execute('insert into admin(username,password,mobile) values(%s, %s, %s)',[user,password,mobile]) # %(n1)s 占位符

#查询数据
# curror.execute('select * from admin') 
# # data_list = curror.fetchall()
# res = curror.fetchone()
# print(res)
# for data in data_list:
#     print(data)

#删除数据
# curror.execute('delete from admin where username=%s',['admin'])

#修改数据
curror.execute('update admin set username=%s where username=%s',['admin','i am name'])
conn.commit()

# 关闭游标和连接
curror.close()
conn.close()