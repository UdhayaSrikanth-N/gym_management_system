from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import *

def dashboard(request):
    context = {
        "member_count": Member.objects.count(),
        "trainer_count": Trainer.objects.count(),
        "equipment_count": Equipment.objects.count(),
        "location": "Chennai",

        "gym_name": "PowerFit Gym",
        "phone": "+91 8072799338",
        "email": "powerfitgym@gmail.com",
        "address": "Anna Nagar, Chennai, Tamil Nadu"
    }
    return render(request, "gymapp/dashboard.html", context)


@login_required
def attendance_view(request):
    message = ""
    member = None
    attendance = None
    hours=None

    if request.method == "POST":
        member_id = request.POST.get("member_id")

        try:
            member = Member.objects.get(member_id=member_id)
        except Member.DoesNotExist:
            message = "Invalid Member ID"
            return render(request, "gymapp/attendance.html", {"message": message})

        today = timezone.now().date()
        attendance, created = Attendance.objects.get_or_create(
            member=member, date=today
        )

        if attendance.check_in is None:
            attendance.check_in = timezone.now()
            attendance.save()
            message = "Workout Started"

        elif attendance.check_out is None:
            attendance.check_out = timezone.now()
            hours = attendance.workout_hours()
            member.total_workout_hours += hours
            member.save()
            attendance.save()
            message = f"Workout Ended ({round(hours,2)} hrs)"

        else:
            message = "ℹ Attendance already completed today"

    return render(request, "gymapp/attendance.html", {
        "member": member,
        "attendance": attendance,
        "message": message,
        "hours": hours,
    })


def report_view(request):
    members = Member.objects.all()
    return render(request, "gymapp/report.html", {"members": members})


def equipment_view(request):
    return render(request, "gymapp/equipment.html", {
        "equipment": Equipment.objects.all()
    })


def trainer_view(request):
    return render(request, "gymapp/trainers.html", {
        "trainers": Trainer.objects.all()
    })


def offer_view(request):
    return render(request, "gymapp/supplements.html", {
        "offers": Supplement.objects.all()
    })
