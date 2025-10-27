from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(label='Nombre', max_length=100,required=True)
    email = forms.EmailField(label='Correo Electrónico',required=True)
    content=forms.CharField(label='Mensaje', widget=forms.Textarea, required=True)

