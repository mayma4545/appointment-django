from django.shortcuts import render, redirect, get_object_or_404
from .forms import ActivityForm
from .models import Activity, Appointment, Photos
from django.utils import timezone
from datetime import date
import random   
import string
import uuid
from .views_search_code import search_code

def home(request):
    images = Photos.objects.all()
    return render(request, 'main/index.html', {"img":images })

def sitecreator(request):
    return render(request, 'main/sitecreator.html')

def forecasting(request):
    station = request.GET.get('station', '')
    section = 'FORECASTING'
    request.session['activity'] = section
    return render(request, 'main/forecasting.html', {
        'station': station,
        'section': section,
    })

def observation(request):
    station = request.GET.get('station', '')
    section = 'OBSERVATION'
    request.session['activity'] = section
    return render(request, 'main/observation.html', {
        'station': station,
        'section': section,
    })

def engineering(request):
    station = request.GET.get('station', '')
    section = 'ENGINEERING'
    request.session['activity'] = section
    return render(request, 'main/engineering.html', {
        'station': station,
        'section': section,
    })

def planning(request):
    station = request.GET.get('station', '')
    section = 'PLANNING'
    request.session['activity'] = section
    return render(request, 'main/planning.html', {
        'station': station,
        'section': section,
    })

def details(request):
    station = request.GET.get('station', '')
    section = request.GET.get('section', '')
    type_ = request.GET.get('type', '')

    today = date.today()
    if request.method == 'POST':
            print(request.POST)
            start_date = request.POST.get("start_date")
            end_date = request.POST.get("end_date")
            personnel = request.POST.get("personnel")
            special_dates = request.POST.get("special_dates")
            title = request.POST.get("title")
            venue = request.POST.get("venue")
            beneficiary = request.POST.get("beneficiary")
            male_participants = request.POST.get("male_participants")
            female_participants = request.POST.get("female_participants")
            unique_code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
            apt = Appointment(start_date = start_date, end_date = end_date,
                              activity_name = type_, station = station, 
                              section = section, client = beneficiary, 
                              num_female = female_participants, num_male = male_participants,
                              unique_code = unique_code, special_dates = special_dates,
                              title = title, venue = venue, vprsd_personnel = personnel
                              )
            apt.save()
            return redirect('review', code=unique_code)
    else:
        form = ActivityForm(initial={
            'station': station,
            'section': section,
            'type': type_,
        })
    return render(request, 'main/details.html', {
        'form': form,
        'station': station,
        'section': section,
        'type': type_,
        'today': today,
    })

def photos(request, activity_id=None):
    activity = get_object_or_404(Appointment, id=activity_id) if activity_id else None
    can_upload = True
    if activity and timezone.now().date() < activity.start_date:
        can_upload = False
    if request.method == 'POST' and can_upload:
        # handle photo upload here
        images = request.FILES.getlist("photos")
        for im in images:
            print(im)
            photo = Photos(appointment=activity, image_dir=im)
            photo.save()
        return redirect('home')
    return render(request, 'main/photos.html', {
        'activity': activity,
        'can_upload': can_upload,
        'station': activity.station if activity else '',
        'section': activity.section if activity else '',
        'type': activity.activity_name if activity else '',
        'start_date': activity.start_date if activity else '',
    })

def otherdetails(request):
    station = request.GET.get('station', '')
    section = request.GET.get('section', '')
    request.session['activity'] = section
    return render(request, 'main/otherdetails.html', {
        'station': station,
        'section': section,
    })

def review(request, code):
    activity = Activity.objects.filter(unique_code=code).first()
    return render(request, 'main/review.html', {'code': code, 'activity': activity})

