from django.shortcuts import render,redirect
from app01 import models

# Create your views here.
def depart_list(request):
    # 部门列表
    queryset=models.Department.objects.all()
    return render(request, 'depart_list.html',{"queryset":queryset})

def depart_add(request):
    # 添加部门

    if request.method == 'GET':
        return render(request, 'depart_add.html')
    title=request.POST.get('title')
    models.Department.objects.create(title=title)
    return redirect('/depart/list')

def depart_delete(request):
    # 删除部门
    nid=request.GET.get('nid')
    models.Department.objects.filter(id=nid).delete()
    return redirect('/depart/list')

def depart_edit(request,nid):
    # 修改部门
    if request.method == 'GET':
        row_obj=models.Department.objects.filter(id=nid).first()
        return render(request,'depart_edit.html',{'row_obj':row_obj})
    title=request.POST.get('title')
    models.Department.objects.filter(id=nid).update(title=title)
    return redirect('/depart/list')

def user_list(request):
    # 用户管理
    queryset=models.UserInfo.objects.all()
    for obj in queryset:
        print(obj.id,obj.name,
        obj.create_time.strftime('%Y-%m-%d'),
        obj.get_gender_display(),
        obj.depart.title)
    return render(request, 'user_list.html',{"queryset":queryset})

# modelsForm
from django import forms
class UserInfoModelForm(forms.ModelForm):
    class Meta:
        model=models.UserInfo
        fields=['name','password','age','account','create_time','depart','gender']
        widgets={
            'name':forms.widgets.TextInput(attrs={'class':'form-control'}),
            'password':forms.widgets.PasswordInput(attrs={'class':'form-control'}),
            'age':forms.widgets.NumberInput(attrs={'class':'form-control'}),
            'account':forms.widgets.NumberInput(attrs={'class':'form-control'}),
            'create_time':forms.widgets.DateTimeInput(attrs={'class':'form-control'}),
            'depart':forms.widgets.Select(attrs={'class':'form-control'}),
            'gender':forms.widgets.Select(attrs={'class':'form-control'}),
        }
def user_add(request):
    # 添加用户
    
    if request.method == 'GET':
        form = UserInfoModelForm()
        return render(request, 'user_add.html',{'form':form})
    form = UserInfoModelForm(data=request.POST)
    if form.is_valid():
        form.save()
        return redirect('/user/list')
    return render(request, 'user_add.html',{'form':form})


def user_delete(request):
    # 删除用户
    nid=request.GET.get('nid')
    models.UserInfo.objects.filter(id=nid).delete()
    return redirect('/user/list')

def user_edit(request,nid):
    # 修改用户
    row_obj=models.UserInfo.objects.filter(id=nid).first()
    if request.method == 'GET':
        form = UserInfoModelForm(instance=row_obj)
        return render(request,'user_edit.html',{'form':form})
    form = UserInfoModelForm(data=request.POST,instance=row_obj)
    if form.is_valid():
        form.save()
        return redirect('/user/list')
    return render(request, 'user_edit.html',{'form':form})

from django.core.validators import RegexValidator
class PrettyNumModelForm(forms.ModelForm):
    mobile=forms.CharField(
        label="手机号",
        # validators=[RegexValidator(r'^1/d[3-9]/d{9}$','手机号错误'),],
    )
    class Meta:
        model=models.PrettyNum
        fields=['mobile','price','level','status']
        widgets={
            'mobile':forms.widgets.TextInput(attrs={'class':'form-control'}),
            'price':forms.widgets.NumberInput(attrs={'class':'form-control'}),
            'level':forms.widgets.Select(attrs={'class':'form-control'}),
            'status':forms.widgets.Select(attrs={'class':'form-control'}),
            }
     
def pretty_list(request):
    # 靓号管理
    query=request.GET.get('q','')
    page=int(request.GET.get('p','1'))
    start=(page - 1) * 10
    end=page * 10
    queryset=models.PrettyNum.objects.filter(mobile__contains=query)[start:end]
    return render(request, 'pretty_list.html',{'queryset':queryset})

def pretty_add(request):
    if request.method == 'GET':
        form=PrettyNumModelForm()   
        return render(request,'pretty_add.html',{'form':form})
    form=PrettyNumModelForm(data=request.POST)   
    if form.is_valid():
        form.save()
        return redirect('/pretty/list')
    return render(request,'pretty_add.html',{'form':form})

def admin_list(request):
     queryset=models.Admin.objects.all()
     return render(request,'admin_list.html',{'queryset':queryset})

from django.core.exceptions import ValidationError
import hashlib
class Admin2ModelForm(forms.ModelForm):
    confirm_password=forms.CharField(label='确认密码',widget=forms.PasswordInput)
    class Meta:
        model=models.Admin
        fields=['username','password','confirm_password']
        widgets={
            'password':forms.PasswordInput
        }
    def clean_password(self):
        pwd=self.cleaned_data.get('password')
        obj=hashlib.md5()
        obj.update(pwd.encode('UTF-8'))
        return obj.hexdigest()
    def clean_confirm_password(self):
        pwd=self.cleaned_data.get('password')
        confirm_password=self.cleaned_data.get('confirm_password')
        obj=hashlib.md5()
        obj.update(confirm_password.encode('UTF-8'))
        if pwd != obj.hexdigest():
            raise ValidationError('密码不一致')
        return obj.hexdigest

def admin_add(request):
    if request.method == 'GET':
        form=Admin2ModelForm()
        return render(request,'change.html',{'form':form,'title':'添加管理员'})
    form=Admin2ModelForm(data=request.POST)   
    if form.is_valid():
        form.save()
        return redirect('/admin/list')
    return render(request,'change.html',{'form':form,'title':'添加管理员'})


def admin_edit(request,nid):
    row_obj=models.Admin.objects.filter(id=nid).first()
    if request.method == 'GET':
        form=AdminModelForm(instance=row_obj)
        return render(request,'change.html',{'form':form,'title':'编辑管理员'})
    form=AdminModelForm(data=request.POST,instance=row_obj)
    if form.is_valid():
        form.save()
        return redirect('/admin/list')
    return render(request,'change.html',{'form':form,'title':'编辑管理员'})

class AdminModelForm(forms.ModelForm):
    class Meta:
        model=models.Admin
        fields=['password']
        widgets={
            'password':forms.PasswordInput(render_value=True)
        }
    def clean_password(self):
        pwd=self.cleaned_data.get('password')
        obj=hashlib.md5()
        obj.update(pwd.encode('UTF-8'))
        md5=obj.hexdigest()
        exists=models.Admin.objects.filter(id=self.instance.pk,password=md5).exists()
        if exists:
            raise ValidationError('以存在')
        return md5

def admin_reset(request,nid):
    row_obj=models.Admin.objects.filter(id=nid).first()
    if request.method == 'GET':
        form=AdminModelForm(instance=row_obj)
        return render(request,'change.html',{'form':form,'title':'修改密码'})
    form=AdminModelForm(data=request.POST,instance=row_obj)
    if form.is_valid():
        form.save()
        return redirect('/admin/list')
    return render(request,'change.html',{'form':form,'title':'修改密码'})

from django import forms
import hashlib

class LoginForm(forms.Form):
    username = forms.CharField(label='用户名', widget=forms.TextInput(attrs={'class': 'form-control'}))
    password = forms.CharField(label='密码', widget=forms.PasswordInput(attrs={'class': 'form-control'}))
    code= forms.CharField(label='验证码', widget=forms.TextInput(attrs={'class': 'form-control'}))
    # 钩子
    def clean_password(self):
        pwd = self.cleaned_data.get('password')
        if pwd:
            obj = hashlib.md5()
            obj.update(pwd.encode('UTF-8'))
            md5 = obj.hexdigest()
            return md5
        return pwd

def login(request):
    if request.method == 'GET':
        form = LoginForm()
        return render(request, 'login.html', {'form': form})
    form = LoginForm(data=request.POST)
    if form.is_valid():
        img_code = form.cleaned_data.pop('code')
        code = request.session.get('img_code',"")
        if img_code.upper() != code.upper():
            form.add_error('code', '验证码错误')
            return render(request, 'login.html', {'form': form})
        admin_obj = models.Admin.objects.filter(**form.cleaned_data).first()
        if not admin_obj:
            form.add_error("password", "用户名密码错误")
            return render(request, 'login.html', {'form': form})
        request.session['info'] = {"id": admin_obj.id, "username": admin_obj.username}
        request.session.set_expiry(60 * 60 * 24 * 7)
        return redirect('admin/list')
    return render(request, 'login.html', {'form': form})

from io import BytesIO
from app01.utils.code import get_code
from django.http import HttpResponse
def login_img(request):
    stream = BytesIO()
    code, image = get_code()
    request.session['img_code']=code
    request.session.set_expiry(60)
    image.save(stream, 'png')
    return HttpResponse(stream.getvalue())

def logout(request):
    request.session.clear()
    return redirect('/login')

class OderModelForm(forms.ModelForm):
    class Meta:
        model=models.Oder
        exclude=['oid','admin']
        # fields=['oid','title','price','status','admin']
        # widgets={
        #     'admin':forms.widgets.Select(attrs={'class':'form-control'}),
        # }

def oder_list(request):
    form=OderModelForm()
    queryset=models.Oder.objects.all()
    print(request.session['info']['id'])
    return render(request,'oder_list.html',{'queryset':queryset,'form':form})

from django.http import JsonResponse
import random
from django.views.decorators.csrf import csrf_exempt
@csrf_exempt
def oder_add(request):
    
    form=OderModelForm(data=request.POST)
    # print(form.instance.price)
    if form.is_valid():
        form.instance.admin_id=request.session['info']['id']
        form.instance.oid=random.randint(4000,50000)
        form.save()
        return JsonResponse({"status":True})
    return JsonResponse({"status":False})
    
def oder_edit(request, nid):
    try:
        order = models.Oder.objects.get(id=nid)
        form = OderModelForm(data=request.POST, instance=order)
        if form.is_valid():
            form.save()
            return JsonResponse({"status": True})
        return JsonResponse({"status": False, "errors": form.errors})
    except models.Oder.DoesNotExist:
        return JsonResponse({"status": False, "error": "Order not found"})







