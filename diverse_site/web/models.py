from django.db import models

# Create your models here.
class BaseModel (models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        abstract = True

class WebInfo(models.Model):
    author=models.CharField(max_length=16,default="未知",verbose_name="作者")
    description = models.CharField(max_length=255,default="什么都没留下",verbose_name="简介")
    title = models.CharField(max_length=32,default="网站标题",verbose_name="标题")
    copyright = models.CharField(max_length=255,default="Copyright&copy;2025. All Rights Reserved.",verbose_name="版权信息")
    build_time = models.DateTimeField(auto_now_add=True,verbose_name="网站搭建时间")
    run_time = models.IntegerField(default=1,verbose_name="网站运行时间")



# 导航标题
class Navigation(models.Model):
    title = models.CharField(max_length=32,null=True,blank=True,verbose_name="标题")
    link = models.URLField(null=True,blank=True,max_length=32,default="",verbose_name="链接")


class Article(BaseModel):
    pass

class UserInfo(BaseModel):
    username=models.CharField(max_length=30,unique=True)
    name = models.CharField(max_length=30,default=username)
    password = models.CharField(max_length=20)
    email = models.EmailField(null=True,blank=True)
    mobile = models.CharField(max_length=20,null=True,blank=True)
    address=models.CharField(max_length=255,null=True,blank=True)
    avatar=models.ImageField(default="")
    descrition =models.CharField(max_length=100,null=True,blank=True)
    user_type = models.SmallIntegerField(choices=((1,"管理员"),(2,"普通用户")),default=2)

    class Meta:
        verbose_name_plural="User Info"
    