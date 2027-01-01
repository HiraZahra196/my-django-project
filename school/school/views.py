
from django.shortcuts import render, redirect


# Student Profile
def intro(request):

    intro = {
        "name": "Hira",
        "semester": "3rd",
        "section": "A",
        "roll": "2025-KIU-BS4460",
        "academic_year": "2025-2029",
        "gender": "Female",
        "religion": "Islam",
        "blood_group": "B+",
        "phone_num": "03XXXXXXXXX",

        "hobbies": [
            "Working on Computer",
            "Writing Novels",
            "Cooking"
        ],

        "qualification": [
            {
                "degree": "Matriculation",
                "board": "FBISE",
                "year": "2023",
                "marks": "690/1100"
            },
            {
                "degree": "FSc",
                "board": "FBISE",
                "year": "2025",
                "marks": "640/1100"
            }
        ],

        "edu_marks": [60, 70, 80, 90, 100],
    }

    return render(request, "index.html", intro)


# Contact Page
def contact(request):

    data = {
        "phone": "03XXXXXXXXX",
        "email": "example@gmail.com",
        "address": "Gilgit",
    }

    return render(request, "contact.html", data)


# Contact Form Submission
def contact_submit(request):

    if request.method == "GET":

        name = request.GET.get("name")
        email = request.GET.get("email")
        message = request.GET.get("message")

        request.session["contact_details"] = {
            "name": name,
            "email": email,
            "message": message,
        }

        return redirect("contact_details")

    return redirect("contact")


# Contact Details Page
def contact_details(request):

    data = request.session.get("contact_details", {})

    return render(request, "contact_details.html", data)


# Registration Page
def registration(request):

    return render(request, "registration.html")


# Registration Form Submission
def registration_submit(request):

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        semester = request.POST.get("semester")
        section = request.POST.get("section")

        request.session["registration_details"] = {
            "name": name,
            "email": email,
            "phone": phone,
            "semester": semester,
            "section": section,
        }

        return redirect("registration_details")

    return redirect("registration")


# Registration Details Page
def registration_details(request):

    data = request.session.get("registration_details", {})

    return render(request, "registration_details.html", data)
