from django.shortcuts import HttpResponse, render, redirect # pyright: ignore[reportMissingModuleSource]
from .models import User

def home (req):
     return render(req, 'home.html')
def about_page (req):
     return render(req, 'about.html')
def contact_page (req):
     return render(req, 'contact.html')
def user_list (req):
     data = User.objects.all()
     context = {
          "d": data
     }
     return render(req, 'user.html', context)
def user_data(req):
    if req.method == 'POST':
        username = req.POST.get('username')
        location = req.POST.get('location')
        age = req.POST.get('age')

        User.objects.create(
            username=username,
            location=location,
            age=age
        )

        return redirect('user')

    return render(req, 'userData.html')