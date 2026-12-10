from django.shortcuts import render, HttpResponse
from .models import UserInfo 

# Create your views here.
def index(request):
    return HttpResponse("This is homepage")

def GetAddUserPage(request):
  return render(request, 'adduser.html')


def AddUser(request):
  if request.method == 'POST':
    username = request.POST['uname']
    password = request.POST['passwd']
    mobile_no = request.POST['mobno']

    UserInfo.objects.create(
        username=username, password=password, mobileno=mobile_no
    )
    return render(
        request, 'adduser.html', {'msg': 'User Create successfully !!!'}
    )

  # Runs when request.method == "GET"
  return render(request, 'adduser.html')
