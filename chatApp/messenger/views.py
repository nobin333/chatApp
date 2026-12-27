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
        u = req.POST.get('username')
        l = req.POST.get('location')
        a = req.POST.get('age')

        User.objects.create(
            username=u,
            location=l,
            age=a
        )

        return redirect('user')

    return render(req, 'userData.html')
def user_data_update(req, pk):
     data = User.objects.get(id=pk)
     if req.method == "POST":
             u = req.POST.get('username')
             l = req.POST.get('location')
             a = req.POST.get('age') 
             data = User(id=pk, username=u, location=l, age=a)
             data.save()
             return redirect("user")    
     return render(req, "userDataUpdate.html", {'d': data})
def user_data_delete(req, pk):
     data = User.objects.get(id=pk)
     data.delete()
     return redirect('user')

