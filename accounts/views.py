from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate, get_user_model
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.generic import CreateView, UpdateView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .forms import RegisterForm, LoginForm, CandidateProfileForm, EmployerProfileForm, UserProfileForm, EducationForm, WorkExperienceForm, CertificationForm
from .models import CandidateProfile, EmployerProfile, Education, WorkExperience, Certification

User = get_user_model()


def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard:index')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Create profile based on role
            if user.role == 'candidate':
                CandidateProfile.objects.create(user=user)
            elif user.role == 'employer':
                EmployerProfile.objects.create(user=user)
            login(request, user)
            messages.success(request, f"Welcome {user.first_name}! Your account has been created.")
            return redirect('dashboard:index')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard:index')
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            next_url = request.GET.get('next', 'dashboard:index')
            messages.success(request, f"Welcome back, {user.first_name}!")
            return redirect(next_url)
        else:
            messages.error(request, "Invalid email or password.")
    else:
        form = LoginForm()
    return render(request, 'accounts/login.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('core:home')


@login_required
def profile_view(request):
    user = request.user
    if user.is_candidate:
        profile, _ = CandidateProfile.objects.get_or_create(user=user)
        return render(request, 'accounts/candidate_profile.html', {'profile': profile})
    elif user.is_employer:
        profile, _ = EmployerProfile.objects.get_or_create(user=user)
        return render(request, 'accounts/employer_profile.html', {'profile': profile})
    return redirect('dashboard:index')


@login_required
def edit_profile_view(request):
    user = request.user
    user_form = UserProfileForm(instance=user)

    if user.is_candidate:
        profile, _ = CandidateProfile.objects.get_or_create(user=user)
        profile_form = CandidateProfileForm(instance=profile)
        if request.method == 'POST':
            user_form = UserProfileForm(request.POST, request.FILES, instance=user)
            profile_form = CandidateProfileForm(request.POST, request.FILES, instance=profile)
            if user_form.is_valid() and profile_form.is_valid():
                user_form.save()
                profile_form.save()
                messages.success(request, "Profile updated successfully!")
                return redirect('accounts:profile')
        return render(request, 'accounts/edit_candidate_profile.html', {
            'user_form': user_form, 'profile_form': profile_form
        })

    elif user.is_employer:
        profile, _ = EmployerProfile.objects.get_or_create(user=user)
        profile_form = EmployerProfileForm(instance=profile)
        if request.method == 'POST':
            user_form = UserProfileForm(request.POST, request.FILES, instance=user)
            profile_form = EmployerProfileForm(request.POST, instance=profile)
            if user_form.is_valid() and profile_form.is_valid():
                user_form.save()
                profile_form.save()
                messages.success(request, "Profile updated successfully!")
                return redirect('accounts:profile')
        return render(request, 'accounts/edit_employer_profile.html', {
            'user_form': user_form, 'profile_form': profile_form
        })


@login_required
def add_education(request):
    if request.method == 'POST':
        form = EducationForm(request.POST)
        if form.is_valid():
            edu = form.save(commit=False)
            edu.candidate = request.user.candidate_profile
            edu.save()
            messages.success(request, "Education added!")
            return redirect('accounts:profile')
    else:
        form = EducationForm()
    return render(request, 'accounts/education_form.html', {'form': form, 'action': 'Add'})


@login_required
def delete_education(request, pk):
    edu = get_object_or_404(Education, pk=pk, candidate=request.user.candidate_profile)
    edu.delete()
    messages.success(request, "Education deleted.")
    return redirect('accounts:profile')


@login_required
def add_experience(request):
    if request.method == 'POST':
        form = WorkExperienceForm(request.POST)
        if form.is_valid():
            exp = form.save(commit=False)
            exp.candidate = request.user.candidate_profile
            exp.save()
            messages.success(request, "Experience added!")
            return redirect('accounts:profile')
    else:
        form = WorkExperienceForm()
    return render(request, 'accounts/experience_form.html', {'form': form, 'action': 'Add'})


@login_required
def delete_experience(request, pk):
    exp = get_object_or_404(WorkExperience, pk=pk, candidate=request.user.candidate_profile)
    exp.delete()
    messages.success(request, "Experience deleted.")
    return redirect('accounts:profile')
