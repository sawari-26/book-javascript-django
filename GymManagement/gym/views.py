from django.shortcuts import render, redirect, get_object_or_404
from .models import Person
from .forms import PersonForm

# Display all persons
def person_list(request):
    persons = Person.objects.all()
    return render(request, 'gym/person_list.html',
                  {'persons': persons})

# Add person
def person_create(request):
    form = PersonForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('person_list')

    return render(request, 'gym/person_form.html',
                  {'form': form})

# Update person
def person_update(request, pk):
    person = get_object_or_404(Person, pk=pk)
    form = PersonForm(request.POST or None, instance=person)

    if form.is_valid():
        form.save()
        return redirect('person_list')

    return render(request, 'gym/person_form.html',
                  {'form': form})

# Delete person
def person_delete(request, pk):
    person = get_object_or_404(Person, pk=pk)

    if request.method == 'POST':
        person.delete()
        return redirect('person_list')

    return render(request, 'gym/person_delete.html',
                  {'person': person})