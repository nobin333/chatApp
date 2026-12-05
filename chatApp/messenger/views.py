from django.shortcuts import HttpResponse, render # pyright: ignore[reportMissingModuleSource]

def home (req):
     return render(req, 'home.html')
def contact_page (req):
     return render(req, 'contact.html')