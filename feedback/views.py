from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import login,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm

from .models import Feedback,Category
from .forms import FeedbackForm,RegisterForm

def review(request):

    feedbacks = Feedback.objects.all()

    search = request.GET.get('search')

    if search:
        feedbacks = feedbacks.filter(product__icontains=search)

    category = request.GET.get('category')

    if category:
        feedbacks = feedbacks.filter(category_id=category)

    sort = request.GET.get('sort', 'newest')

    if sort == 'oldest':
        feedbacks = feedbacks.order_by('created_at')
    else:
        feedbacks = feedbacks.order_by('-created_at')

    categories = Category.objects.all()

    return render(request, 'home.html', {
        'feedbacks': feedbacks,
        'categories': categories,
    })


@login_required(login_url='login')

def add_feedback(request):
    form=FeedbackForm()

    if request.method=='POST':
        form=FeedbackForm(request.POST)

        if form.is_valid():
            feedback=form.save(commit=False)
            feedback.user=request.user
            feedback=form.save()

            return redirect('review')
        
    return render(request,'add_feedback.html',{'form':form})

@login_required

def edit_feedback(request,id):
    feedback=get_object_or_404(Feedback,id=id,user=request.user)

    form=FeedbackForm(instance=feedback)

    if request.method=='POST':
        form=FeedbackForm(request.POST or None ,instance=feedback)
        if form.is_valid():
            form.save()
            return redirect('review')
    return render(request,'edit_feedback.html',{'form':form})

@login_required

def delete_feedback(request,id):
    feedback=get_object_or_404(Feedback,id=id,user=request.user)

    if request.method=='POST':
        feedback.delete()
        return redirect('review')


def register(request):
    form=RegisterForm

    if request.method=='POST':
        form=RegisterForm(request.POST)

        if form.is_valid():
            user=form.save()
            login(request,user)
            return redirect('review')
    return render(request, 'register.html',{'form':form})

def user_login(request):
    form=AuthenticationForm

    if request.method=='POST':
        form=AuthenticationForm(request,data=request.POST)

        if form.is_valid():
            login(request, form.get_user())
            return redirect('about')
    return render(request,'login.html',{'form':form})

@login_required

def user_logout(request):
    logout(request)
    return redirect('login')


def feedback_detail(request, id):

    feedback = get_object_or_404(Feedback, id=id)

    return render(request, 'feedback_detail.html', {
        'f': feedback
    })

def about(request):
    return render(request,'about.html')