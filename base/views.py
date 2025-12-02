from django.shortcuts import render, redirect
from .models import Room
from .forms import RoomForm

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
    form = RoomForm()
    if request.method == "POST":
        form = RoomForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home")

    context = {"form": form}
    return render(request, "base/room_form.html", context)


def updateRoom(request, pk):
    room = Room.objects.get(id=pk)
    form = RoomForm(instance=room)

    if request.method == "POST":
        form = RoomForm(request.POST, instance=room)
        if form.is_valid():
            form.save()
            return redirect("home")

    context = {"form": form}
    return render(request, "base/room_form.html", context)

def deleteRoom(request,pk):
    room = Room.objects.get(id=pk)
    if request.method == "POST":
        room.delete()
        return redirect('home')
    return render(request,'base/delete.html',{'obj':room})
