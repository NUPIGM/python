# Django 博客项目
## 开始前
虚拟环境位置
``` bash
source ../myenv/bin/activate
``` 
创建项目与应用命令
``` bash
django-admin startproject diversesite
django-admin startapp web
```
创建数据表模块命令
``` bash
python3 manage.py makemigrations
python3 manage.py migrate
```
``` bash
python3 manage.py runserver
```
``` python
print("hello,world")
```