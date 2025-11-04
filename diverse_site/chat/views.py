from django.http import HttpResponse
from django.shortcuts import render
from django.views import View

# Create your views here.
class Chat(View):
  def get(self,request):
    return render(request,'index2.html')