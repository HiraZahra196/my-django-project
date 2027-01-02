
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

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        request.session["contact_details"] = {
            "name": name,
            "email": email,
            "message": message,
        }

        return redirect("contact_details")

    return redirect("contact")


# Contact Success Page
def contact_details(request):

    data = request.session.get("contact_details", {})

    return render(request, "contact_details.html", data)


# About Us Page
def aboutus(request):

    return render(request, "aboutus.html")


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


# Students Data
STUDENTS = [
    {
        "id": 1,
        "name": "Hira Zahra",
        "roll": "101",
        "course": "BS Computer Science",
        "semester": "5th",
        "age": 20,
        "bio": "I love web development.",
        "hobbies": "Coding, Reading",
        "email": "hira@example.com",
        "phone": "0300-0000001",
        "city": "Gilgit",
        "address": "Gilgit, Pakistan",
        "cgpa": "3.5",
        "attendance": "90%"
    },
    {
        "id": 2,
        "name": "Ali Khan",
        "roll": "102",
        "course": "BS Computer Science",
        "semester": "5th",
        "age": 21,
        "bio": "I like databases.",
        "hobbies": "Football, Music",
        "email": "ali@example.com",
        "phone": "0300-0000002",
        "city": "Skardu",
        "address": "Skardu, Pakistan",
        "cgpa": "3.2",
        "attendance": "85%"
    },
    {
        "id": 3,
        "name": "Fatima Noor",
        "roll": "103",
        "course": "BS Information Technology",
        "semester": "3rd",
        "age": 19,
        "bio": "I enjoy designing websites.",
        "hobbies": "Drawing, Coding",
        "email": "fatima@example.com",
        "phone": "0300-0000003",
        "city": "Hunza",
        "address": "Hunza, Pakistan",
        "cgpa": "3.8",
        "attendance": "95%"
    },
    {
        "id": 4,
        "name": "Ahmed Raza",
        "roll": "104",
        "course": "BS Software Engineering",
        "semester": "7th",
        "age": 22,
        "bio": "I want to become a software engineer.",
        "hobbies": "Gaming, Cricket",
        "email": "ahmed@example.com",
        "phone": "0300-0000004",
        "city": "Chilas",
        "address": "Chilas, Pakistan",
        "cgpa": "3.4",
        "attendance": "88%"
    },
    {
        "id": 5,
        "name": "Ayesha Bibi",
        "roll": "105",
        "course": "BS Computer Science",
        "semester": "1st",
        "age": 18,
        "bio": "I am learning Django.",
        "hobbies": "Reading, Painting",
        "email": "ayesha@example.com",
        "phone": "0300-0000005",
        "city": "Gilgit",
        "address": "Gilgit, Pakistan",
        "cgpa": "3.6",
        "attendance": "92%"
    },
]


# Students Page
def students_page(request):

    return render(request, "students.html", {
        "students": STUDENTS
    })


# Individual Student Details
def student_detail(request, student_id):

    student = None

    for s in STUDENTS:
        if s["id"] == student_id:
            student = s
            break

    return render(request, "student_detail.html", {
        "student": student
    })

