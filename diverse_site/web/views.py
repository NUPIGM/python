from django.shortcuts import render
from django.views import View
from . import models
from django import forms
# Create your views here.

class IndexModelForm(forms.ModelForm):
  class Meta:
    model=models.WebInfo
    fields=["title","author"]
    
class Index(View):
  def get(self,request):
    return render(request,'index.html')

class Video(View):
  def get(self,request):
    return render(request,'video.html')

  
class Article(View):
  def get(self,request):
    pass
  
class Talk(View):
  def get(self,request):
    pass
  



