from django.shortcuts import redirect

def rooturl(request):
    if request.user.is_authenticated:
        return redirect("store")
    else:
        return redirect("login")
