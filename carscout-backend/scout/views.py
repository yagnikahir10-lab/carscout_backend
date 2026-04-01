from email.message import Message

from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Car, CarImage
from .forms import CarForm, CarImageFormSet

# Create your views here.
@login_required(login_url="login/") #check in core.urls.py login name should exist..
def ownerDashboardView(request):
    return render(request,"scout/owner_dashboard.html")

@login_required(login_url="login/")
def userDashboardView(request):
    return render(request,"scout/user_dashboard.html")


def car_list(request):
    cars = Car.objects.all().order_by('-created_at')
    return render(request, 'cars/car_list.html', {'cars': cars})



@login_required
def car_create(request):
    form = CarForm(request.POST or None)
    formset = CarImageFormSet(
        request.POST or None,
        request.FILES or None,
        queryset=CarImage.objects.none()
    )

    if form.is_valid() and formset.is_valid():
        car = form.save(commit=False)
        car.seller = request.user
        car.save()

        for image_form in formset:
            if image_form.cleaned_data:
                CarImage.objects.create(
                    car=car,
                    image=image_form.cleaned_data['image']
                )

        return redirect('car_list')

    return render(request, 'cars/car_form.html', {
        'form': form,
        'formset': formset
    })


from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from django.http import HttpResponseForbidden
from .models import Car


@login_required
def car_delete(request, pk):

    car = get_object_or_404(Car, pk=pk, seller=request.user)

    if request.method == "POST":
        car.delete()
        return redirect("my_listings")

    return redirect("my_listings")

from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from scout.models import Car



def home(request):

    electric_cars = Car.objects.filter(fuel_type="Electric")[:4]
    petrol_cars = Car.objects.filter(fuel_type="Petrol")[:4]
    diesel_cars = Car.objects.filter(fuel_type="Diesel")[:4]
    hybrid_cars = Car.objects.filter(fuel_type="Hybrid")[:4]

    return render(request, "core/home.html", {
        "electric_cars": electric_cars,
        "petrol_cars": petrol_cars,
        "diesel_cars": diesel_cars,
        "hybrid_cars": hybrid_cars,
    })

from django.contrib.auth import logout
from django.shortcuts import redirect

def user_logout(request):
    logout(request)
    return redirect('home')

from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import Car


from django.shortcuts import render, get_object_or_404
from .models import Car


def car_detail(request, pk):

    car = get_object_or_404(Car, pk=pk)

    # similar cars based on maker
    similar_cars = Car.objects.filter(
        maker=car.maker
    ).exclude(pk=car.pk)[:4]

    context = {
        "car": car,
        "similar_cars": similar_cars
    }

    return render(request, "cars/car_detail.html", context)


from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import ChatMessage, Car


@login_required
def send_message(request, car_id):

    if request.method == "POST":

        message = request.POST.get("message")

        car = Car.objects.get(id=car_id)

        ChatMessage.objects.create(
            sender=request.user,
            receiver=car.seller,
            car=car,
            message=message
        )

        return JsonResponse({"status": "sent"})


@login_required
def load_messages(request, car_id):

    car = Car.objects.get(id=car_id)

    messages = ChatMessage.objects.filter(
        car=car
    ).order_by("timestamp")

    data = []

    for msg in messages:

        data.append({
            "sender": msg.sender.username,
            "message": msg.message,
        })

    return JsonResponse(data, safe=False)

from django.contrib.auth.decorators import login_required
from .models import Car


@login_required
def my_listings(request):

    my_cars = Car.objects.filter(seller=request.user)

    return render(request,
        "cars/my_listings.html",
        {"my_cars": my_cars}
    )

from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .models import Car
from .forms import CarForm


@login_required
def edit_car(request, pk):

    car = get_object_or_404(Car, pk=pk, seller=request.user)

    if request.method == "POST":

        form = CarForm(
            request.POST,
            request.FILES,
            instance=car
        )

        if form.is_valid():
            form.save()
            return redirect("my_listings")

    else:

        form = CarForm(instance=car)

    return render(
        request,
        "cars/edit_car.html",
        {"form": form}
    )

from django.db.models import Q
from .models import Car


def car_list(request):

    cars = Car.objects.all().order_by("-created_at")

    query = request.GET.get("q")

    if query:

        cars = cars.filter(

            Q(maker__icontains=query) |
            Q(model__icontains=query) |
            Q(fuel_type__icontains=query) |
            Q(transmission__icontains=query) |
            Q(color__icontains=query) |
            Q(seller_city__icontains=query)

        )

    return render(request, "cars/car_list.html", {

        "cars": cars

    })

from .models import Car


def compare_cars(request):

    ids = request.GET.get("ids")

    cars = []

    if ids:

        id_list = ids.split(",")

        cars = Car.objects.filter(id__in=id_list)

    return render(

        request,

        "cars/compare.html",

        {"cars": cars}

    )

from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import Car


@login_required
def toggle_wishlist(request, car_id):

    car = get_object_or_404(Car, id=car_id)

    if request.user in car.wishlist.all():

        car.wishlist.remove(request.user)

        return JsonResponse({"status": "removed"})

    else:

        car.wishlist.add(request.user)

        return JsonResponse({"status": "added"})


@login_required
def wishlist_view(request):

    cars = request.user.wishlist_cars.all()

    return render(
        request,
        "cars/wishlist.html",
        {"cars": cars}
    )

from .models import TestRide
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required


from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import Car, TestRide


@login_required
def schedule_test_ride(request, car_id):

    car = get_object_or_404(Car, id=car_id)


    # Prevent seller booking own car
    if request.user == car.seller:
        return HttpResponseForbidden("Sellers cannot book their own car.")


    # Only buyers allowed
    if request.user.role != "buyer":
        return HttpResponseForbidden("Only buyers can schedule test rides.")


    if request.method == "POST":

        ride_date = request.POST.get("ride_date")
        ride_time = request.POST.get("ride_time")
        message = request.POST.get("message")


        TestRide.objects.create(

            car=car,
            buyer=request.user,
            seller=car.seller,
            ride_date=ride_date,
            ride_time=ride_time,
            message=message

        )


        return redirect("car_detail", car.id)


    return render(
        request,
        "cars/schedule_test_ride.html",
        {"car": car}
    )

@login_required
def seller_test_rides(request):

    if request.user.role != "seller":

        return HttpResponseForbidden(
            "Only sellers can view test ride requests."
        )

    rides = TestRide.objects.filter(
        seller=request.user
    ).order_by("-created_at")

    return render(
        request,
        "cars/test_rides.html",
        {"rides": rides}
    )

@login_required
def approve_test_ride(request, ride_id):

    ride = get_object_or_404(TestRide, id=ride_id)

    if request.user != ride.seller:

        return HttpResponseForbidden()

    ride.status = "Approved"
    ride.save()

    return redirect("seller_test_rides")


@login_required
def reject_test_ride(request, ride_id):

    ride = get_object_or_404(TestRide, id=ride_id)

    if request.user != ride.seller:

        return HttpResponseForbidden()

    ride.status = "Rejected"
    ride.save()

    return redirect("seller_test_rides")

from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.http import HttpResponseForbidden
from .models import TestRide


@login_required
def buyer_test_rides(request):

    if request.user.role != "buyer":
        return HttpResponseForbidden("Only buyers can access this page.")

    rides = TestRide.objects.filter(
        buyer=request.user
    ).select_related("car", "seller").order_by("-created_at")

    return render(
        request,
        "cars/my_test_rides.html",
        {"rides": rides}
    )

from .models import Conversation


@login_required
def start_chat(request, car_id):

    car = get_object_or_404(Car, id=car_id)


    if request.user == car.seller:

        return redirect("chat_list")


    conversation, created = Conversation.objects.get_or_create(

        buyer=request.user,

        seller=car.seller,

        car=car

    )


    return redirect("chat_page", conversation.id)


@login_required
def chat_page(request, conversation_id):

    conversation = get_object_or_404(
        Conversation,
        id=conversation_id
    )

    messages = conversation.messages.all().order_by("timestamp")

    return render(

        request,
        "chat/chat_page.html",

        {
            "conversation": conversation,
            "messages": messages
        }

    )

from django.http import JsonResponse


from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from .models import Conversation, Message


def send_message(request, conversation_id):

    if request.method == "POST":

        conversation = get_object_or_404(
            Conversation,
            id=conversation_id
        )

        text = request.POST.get("text")

        if not text:
            return JsonResponse({"status": "empty"})

        Message.objects.create(

            conversation=conversation,
            sender=request.user,
            text=text

        )

        return JsonResponse({"status": "sent"})

    return JsonResponse({"status": "invalid"})

from django.http import JsonResponse

def load_messages(request, conversation_id):

    conversation = Conversation.objects.get(
        id=conversation_id
    )

    messages = conversation.messages.all().order_by("timestamp")

    data = []

    for msg in messages:

        data.append({

            "sender": msg.sender.email,
            "text": msg.text,
            "time": msg.timestamp.strftime("%H:%M")

        })

    return JsonResponse(data, safe=False)

from .models import Conversation
from django.contrib.auth.decorators import login_required


@login_required
def chat_list(request):

    conversations = Conversation.objects.filter(
        buyer=request.user
    ) | Conversation.objects.filter(
        seller=request.user
    )

    conversations = conversations.distinct()

    return render(

        request,

        "chat/chat_list.html",

        {

            "conversations": conversations

        }

    )