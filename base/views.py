from django.shortcuts import render
from .models import Room

# # create your views here

# # rooms=[
# #     {'id':1,'name':'Lets learn Python ','desc':'Python learning class'},
# #     {'id':2,'name':'Lets learn Django ','desc':'Django learning class'},
# #     {'id':3,'name':'Lets learn Java ','desc':'Java learning class'},
# # ]

# def home(request):
#     rooms=Room.objects.all()
#     context={'rooms': rooms}
#     return render(request,'base/home.html',context)

# def room(request, pk):
#     room = Room.objects.get(id=int(pk))
#     context = {'room': room}
#     return render(request, 'base/room.html', context)


def home(request):
    rooms = Room.objects.all()
    return render(request, "base/home.html", {"rooms": rooms})


def room(request, pk):
    room = Room.objects.get(id=pk)
    return render(request, "base/room.html", {"room": room})


def createRoom(request):
    context = {}
    return render(request, "base/room_form.html", context)
