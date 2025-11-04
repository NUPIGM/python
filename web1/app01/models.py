from django.db import models

# Create your models here.
# models.py

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    published_date = models.DateField()

    def __str__(self):
        return self.title
class Department(models.Model):
    # 部门表
    title = models.CharField(max_length=32, verbose_name='部门标题')
    def __str__(self):
        return self.title


class UserInfo(models.Model):
    # 员工表
    name = models.CharField(max_length=32, verbose_name='姓名')
    password = models.CharField(max_length=64, verbose_name='密码')
    age= models.IntegerField(verbose_name='年龄')
    account = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name='工资')
    create_time = models.DateField( verbose_name='创建时间')
    # depart = models.ForeignKey(to='Department', to_field='id',on_delete=models.CASCADE) # 级联删除
    depart = models.ForeignKey(verbose_name='部门',to='Department', to_field='id',on_delete=models.SET_NULL,null=True,blank=True) # 设置为空 
    gender = models.SmallIntegerField(choices=((1, '男'), (2, '女')), verbose_name='性别')
    def __str__(self):
        return self.name

class PrettyNum(models.Model):
    # 靓号表
    mobile = models.CharField(max_length=11,verbose_name='靓号')
    price= models.IntegerField(verbose_name='价格')
    level = models.SmallIntegerField(choices=((1, '1级'), (2, '2级'),(3,'3级')),default=1, verbose_name='会员等级')
    status=models.SmallIntegerField(choices=((1,'占用'),(2,'末占用')),default=2,verbose_name='状态')


class Admin(models.Model):
    username=models.CharField(verbose_name='用户名',max_length=32)
    password=models.CharField(verbose_name='密码',max_length=65)
    def __str__(self):
       return self.username


class Oder(models.Model):
    oid=models.CharField(verbose_name='订单号',max_length=64)
    title=models.CharField(verbose_name='名称',max_length=32)
    price=models.IntegerField(verbose_name='价格')
    status=models.SmallIntegerField(verbose_name='状态',choices=((1,'待支付'),(2,'已支付')),default=1)
    admin=models.ForeignKey(verbose_name='管理员',to='Admin',to_field='id',on_delete=models.CASCADE)






