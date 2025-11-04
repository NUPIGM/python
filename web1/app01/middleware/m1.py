from  django.shortcuts import render,redirect
from django.utils.deprecation import MiddlewareMixin

class AuthMiddleware(MiddlewareMixin):
  def process_request(self,request):
    if request.path_info in ['/login','/login/img']:
       return
    info=request.session.get('info')
    if info:
        return
    return redirect('/login')
    