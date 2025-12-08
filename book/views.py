from django.shortcuts import render, redirect ,get_object_or_404 
from django.core.mail import send_mail
import random
from .models import Booking, OTP, Seat ,Bus ,Review
from django.db.models import Count, Q
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages


def home(request):
    bus_data = Bus.objects.all().annotate(
    seat_count=Count('seats'),
    available_seats=Count('seats', filter=Q(seats__is_booked=False))
    )
    return render(request,'bus/home.html',{'bus_data': bus_data})

def loginn(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request,user)
            return redirect("home")
        else:
            messages.error(request, "Invalid username or password")
            return redirect("login")

    return render(request, "bus/login.html")

def signup(request):
    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password1 = request.POST.get("password1")

        if User.objects.filter(username=username).exists():
            messages.error(request,"Username already taken")
            return redirect("signup")

        user = User.objects.create_user(username=username, email=email, password=password1)
        user.save()
        messages.success(request, "Account created successfully. Please login.")
        return redirect("login")
    
    return render(request, "bus/signup.html")

def user_logout(request):
    logout(request)
    return redirect('login')
    

def seat(request,id):
    print(id)
    bus = get_object_or_404(Bus, id=id)
    seats = Seat.objects.filter(bus=bus)
    available = seats.filter(is_booked=False).count()
    booked = seats.filter(is_booked=True).count()

    return render(request, "bus/seats.html", {
        "bus": bus,
        "seats": seats,
        "available": available,
        "booked": booked,
    })

def booking_page(request):
    seats = request.GET.get("seats")
    bus_id = request.GET.get("bus")

    if request.method == "POST":
        name = request.POST["name"]
        email = request.POST["email"]

        otp_code = str(random.randint(100000, 999999))
        OTP.objects.create(email=email, code=otp_code)

        send_mail(
       "PGM Travellers – Seat Booking Confirmation Code",
       f"""
        Dear Customer,

        Thank you for choosing PGM Travellers!

        To confirm your seat booking, please use the verification code below:

        Your Confirmation Code: {otp_code}

        Please enter this code on the website to complete your seat booking.

        Regards,
        PGM Travellers
         """,
         "your-email@gmail.com",
         [email]
)


        request.session["booking_data"] = {
            "name": name,
            "email": email,
            "seats": seats,
            "bus_id": bus_id,
        }

        return redirect("verify_otp",buss_id=bus_id)

    return render(request, "bus/booking_page.html", {"seats": seats})



def verify_otp(request,buss_id):
    bus = Bus.objects.get(id=buss_id)
    if request.method == "POST":
        entered = request.POST["otp"]

        data = request.session.get("booking_data")
        email = data["email"]

        if OTP.objects.filter(email=email, code=entered).exists():

            booking = Booking.objects.create(
                user = request.user,
                name=data["name"],
                email=data["email"],
                seats=data["seats"],
                bus_id=data["bus_id"],
                departure_time = bus.departure_time,
                arrival_time = bus.arrival_time,
                price = bus.price,
                starting_location = bus.starting_location,
                ending_location =bus.ending_location,
                id_bus=bus.id,
                is_confirmed=True,

            )

            seat_numbers = data["seats"].split(",")

            Seat.objects.filter(
                bus_id=data["bus_id"],
                seat_number__in=seat_numbers
            ).update(is_booked=True)

            return redirect("booking_success", booking_id=booking.id)

        return render(request, "bus/otp_page.html", {"error": "Invalid OTP"})

    return render(request, "bus/otp_page.html")


def booking_success(request, booking_id):
    booking = Booking.objects.get(id=booking_id)
    bus = booking.bus

    subject = "PGM Travellers – Booking Confirmed Successfully"

    message = f"""
Dear {booking.name},

Your seat booking has been successfully confirmed!

Here are your booking details:

🚌 Bus Details
• Bus Name: {bus.name}
• Bus Number: {bus.number}
• From: {bus.starting_location}
• To: {bus.ending_location}
• Departure Time: {bus.departure_time}
• Arrival Time: {bus.arrival_time}

🪑 Seat Details
• Selected Seats: {booking.seats}

👤 Passenger Details
• Name: {booking.name}
• Email: {booking.email}

Thank you for choosing PGM Travellers!
Regards,
PGM Travellers
"""

    send_mail(
        subject,
        message,
        "your-email@gmail.com",    
        [booking.email],           
        fail_silently=False,
    )

    context = {
        "booking": booking,
        "bus": bus,
    }

    return render(request, "bus/booking_success.html", context)

def details_book(request):
    user_bookings = Booking.objects.filter(user=request.user).order_by('-time')
    return render(request,'bus/details.html',{"bookings": user_bookings})

def adm(request):

    buses = Bus.objects.all()
    bus_data = []

    for bus in buses:
        total = bus.seats.count()
        available = bus.seats.filter(is_booked=False).count()

        bus_data.append({
            "id": bus.id,
            "name": bus.name,
            "starting_location": bus.starting_location,
            "ending_location": bus.ending_location,
            "departure_time": bus.departure_time,
            "arrival_time": bus.arrival_time,
            "bus_type": bus.bus_type,
            "price": bus.price,
            "rating": bus.rating,
            "total_seat_count": total,
            "available_seat_count": available,
        })

    counts=Bus.objects.all().count()
    users=User.objects.all().count()
    userss=User.objects.all()
    seats=Seat.objects.filter(is_booked=True).count()
    availabe=Seat.objects.filter(is_booked=False).count()
    activee=Booking.objects.filter(is_confirmed=True).count()
    if request.method=='POST':
        bus_namee=request.POST.get('bus_name')
        bus_typee=request.POST.get('bus_types')
        starting_locat=request.POST.get('bus_from')
        ending_location=request.POST.get('bus_to')
        depart_time=request.POST.get('dept_time')
        arrival_time=request.POST.get('arriv_time')
        bus_price=request.POST.get('bus_price')
        bus_seats=request.POST.get('bus_seats')
        bus_num=request.POST.get('bus_number')
        ratings=request.POST.get('ratings')
        convert=int(bus_seats)
        if Bus.objects.filter(number=bus_num).exists():
            messages.error(request, "Bus number already exists!")
            return redirect("adminn")
        else:
             buses=Bus.objects.create(
                name = bus_namee,
                number = bus_num,
                starting_location = starting_locat,
                ending_location = ending_location,
                departure_time=depart_time,
                arrival_time=arrival_time,
                price=bus_price,
                bus_type=bus_typee,
                rating=ratings,
                total_seats=seats    
               )
             buses.save()
             print("bus added successfully")
             for i in range(1,convert+1):

                seatss=Seat.objects.create(
                   bus=buses,
                   seat_number=str(i),
                   is_booked=False,
                 )
                seatss.save()
                print("seats created successfully")

       
        
    return render(request,'bus/admin_panel.html',{'bus':bus_data,
                                                  'count':counts,
                                                  'users':users,
                                                  'userss':userss,
                                                  'seats':seats,
                                                  'available':availabe,
                                                  'activee':activee,
                                                  })

def rev(request, id_bus):
    busse=Bus.objects.get(id=id_bus)
    if request.method == "POST":

        rating = request.POST.get("rating")
        review_text = request.POST.get("review")
        obj=Review.objects.create(
            username=request.user,
            user=busse,
            email=request.user.email,
            rating=int(rating),
            comment=review_text,
            id_busy=id_bus,
        )

        print("the review has subbmitted successfully") 

    return render(request,'bus/review.html')

def review_display(request, id_bus):
    bus = Bus.objects.get(id=id_bus)
    reviews = Review.objects.filter(id_busy=id_bus)

    return render(request, 'bus/review_display.html', {
        'bus': bus,
        'reviews': reviews
    })

