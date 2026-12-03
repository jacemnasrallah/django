from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import ListView
from .models import Specialty


def Home(request, name):
    return HttpResponse(f'Hello, welcome to the Home page! {name}')


#def ListSpecialties(request):
#    specialties = Specialty.objects.all()

    #return render(
     #   request,
      #  'accounts/list_specialty.html',
     #   {'specialties': specialties}
    #)
class ListSpecialtyView(ListView):
    model = Specialty
    template_name = 'accounts/list_specialty.html'
    context_object_name = 'specialties'

from django.views.generic import CreateView
from django.urls import reverse_lazy
class AddSpecialtyView(CreateView):
    model = Specialty
    template_name = 'accounts/form.html'
    fields = ['name']
    success_url = reverse_lazy('list_specialty')

from django.http import Http404
def DetailsSpecialty(request, id):
    try:
        specialty = Specialty.objects.get(pk=id)
    except Specialty.DoesNotExist:
        raise Http404('Spécialité inexistante')
    return render(request,'accounts/details_specialty.html',{'specialty': specialty}
    )