from django.shortcuts import render, redirect
from django.urls import reverse
from .forms import ContactForm

def contact(request):
    contact_form = ContactForm
    if request.method == 'POST':
        #pass
        contact_form = contact_form(data=request.POST)
        if contact_form.is_valid():
            name = request.POST.get('name','')
            email = request.POST.get('email','')
            content = request.POST.get('content','')
            return redirect(reverse('contact') + '?ok')

    return render(request, 'contact/contacto.html', {'form': contact_form})


