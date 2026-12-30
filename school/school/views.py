from django.shortcuts import render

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
        "phone_num": "03555953236",
        "hobbies": ["Working on Computer", "Writing Novels", "Cooking"],
        "qualification": [
            {"degree": "Matriculation", "board": "FBISE", "year": "2023", "marks": "690/1100"},
            {"degree": "FSc", "board": "FBISE", "year": "2025", "marks": "640/1100"},
        ],
        "edu_marks": [60, 70, 80, 90, 100],
    }
    return render(request, "index.html", intro)

def contact(request):
    sender_name = request.GET.get("name")
    sender_email = request.GET.get("email")
    message = request.GET.get("message")
    data = {
        "phone": "03XXXXXXX",
        "email": "XXX@gmail.com",
        "address": "Gilgit",
        "sender_name": sender_name,
        "sender_email": sender_email,
        "message": message,
    }
    return render(request, "contact.html", data)

def registration(request):
    name = None
    email = None
    phone = None
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
    data = {"name": name, "email": email, "phone": phone}
    return render(request, "registration.html", data)