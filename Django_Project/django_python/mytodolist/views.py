from django import forms
from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse


# Create your views here.
class NewTodoForm(forms.Form):
    todo = forms.CharField(label='Your To do')

def index(request):
    if 'todos' not in request.session:
        request.session['todos'] = []

    return render(request, 'mytodolist/index.html', {
        'todos': request.session['todos']
    })

def add(request):
    if request.method == 'POST':
        form = NewTodoForm(request.POST)
        print(form)
        if form.is_valid:
            todo = form.cleaned_data['todo']
            request.session['todos'] += [todo]
            return HttpResponseRedirect(reverse('mytodolist:index'))
        else:
            return render(request, 'mytodolist/add.html', {
                'form': form
            })

    return render(request, 'mytodolist/add.html', {
        'form': NewTodoForm()
    })
