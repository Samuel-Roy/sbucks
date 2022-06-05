from django.shortcuts import render, redirect
from django.contrib import messages
from . import forms

def register(request):
    if request.method == 'POST':
        form = forms.UserForm(request.POST)  
        if form.is_valid():  
            form.save()
            messages.success(request, 'Account created successfully')
            return redirect('login')
        else:
            messages.warning(request, 'Issue creating account!')
    else:
        form = forms.UserForm()
    context = {  
        'form':form  
    }  
    return render(request, 'registration/register.html', context)  
