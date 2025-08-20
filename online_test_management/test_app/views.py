from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import Subject, Topic, Test, Question, TestResult
from .forms import StudentRegistrationForm, StudentLoginForm, ProfileUpdateForm, TestSelectionForm


def home(request):
    return render(request, "test_app/home.html")


def student_signup(request):
    if request.method == "POST":
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")  # Redirect to dashboard after signup
    else:
        form = StudentRegistrationForm()
    return render(request, "test_app/signup.html", {"form": form})


def student_login(request):
    if request.method == "POST":
        form = StudentLoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("dashboard")
    else:
        form = StudentLoginForm()
    return render(request, "test_app/login.html", {"form": form})


def student_logout(request):
    logout(request)
    return redirect("login")


@login_required
def dashboard(request):
    return render(request, "test_app/dashboard.html")


@login_required
def take_test(request):
    """Allow students to select a subject and topic, then start the test."""
    form = TestSelectionForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        topic = form.cleaned_data["topic"]
        test = Test.objects.filter(topic=topic).first()

        if test:
            return redirect("test_page", test_id=test.id)
        else:
            return render(request, "test_app/take_test.html", {
                "form": form,
                "error": "No tests available for this topic."
            })

    return render(request, "test_app/take_test.html", {"form": form})


@login_required
def get_topics(request, subject_id):
    """Fetch topics based on the selected subject."""
    topics = Topic.objects.filter(subject_id=subject_id).values("id", "name")
    return JsonResponse({"topics": list(topics)})


@login_required
def test_page(request, test_id):
    """Display the test page with questions."""
    test = get_object_or_404(Test, id=test_id)
    questions = test.questions.all()

    if request.method == "POST":
        return submit_test(request, test_id)  # Use submit_test function for processing

    return render(request, "test_app/test_page.html", {
        "test": test,
        "questions": questions
    })
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from test_app.models import Test, Question, TestResult

@login_required
def submit_test(request, test_id):
    test = get_object_or_404(Test, id=test_id)
    questions = Question.objects.filter(test=test)
    total_questions = questions.count()
    score = 0

    if request.method == "POST":
        for question in questions:
            selected_answer = request.POST.get(f"question_{question.id}")
            if selected_answer and int(selected_answer) == question.correct_option:
                score += 4

        # Save result in the database
        TestResult.objects.create(
            student=request.user,
            test=test,
            score=score,
            total_questions=total_questions
        )

        return redirect('view_results')  # Redirect to results page

    return render(request, 'test_app/test_page.html', {'test': test, 'questions': questions})

@login_required
def view_results(request):
    """Display the student's test results."""
    results = TestResult.objects.filter(student=request.user)
    return render(request, "test_app/view_results.html", {"results": results})


@login_required
def update_profile(request):
    """Allow students to update their profile."""
    if request.method == "POST":
        form = ProfileUpdateForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect("dashboard")  # Redirect to dashboard after updating profile
    else:
        form = ProfileUpdateForm(instance=request.user)

    return render(request, "test_app/update_profile.html", {"form": form})
