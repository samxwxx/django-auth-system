# auth_app/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import CustomUserCreationForm, LoginForm, UserProfileForm, UserUpdateForm, AdminUserUpdateForm
from .models import UserProfile


def is_admin(user):
    return user.is_superuser

def home(request):
    return render(request, 'home.html')

def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.create(user=user)
            messages.success(request, 'Account created successfully! Please login.')
            return redirect('login')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = CustomUserCreationForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            if user.is_superuser:
                return redirect('admin_dashboard')
            else:
                return redirect('user_dashboard')
        else:
            if User.objects.filter(username=username).exists():
                messages.error(request, 'Invalid password.')
            else:
                messages.error(request, 'User not found. Please check your username or register.')
    
    return render(request, 'login.html', {'form': LoginForm()})

def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')

@login_required
def user_dashboard(request):
    try:
        profile = request.user.userprofile
    except UserProfile.DoesNotExist:
        profile = UserProfile.objects.create(user=request.user)
    return render(request, 'user_dashboard.html', {'profile': profile})

@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    users = User.objects.all().order_by('-date_joined')
    return render(request, 'admin_dashboard.html', {'users': users})

@login_required
def user_profile(request):
   
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = UserProfileForm(request.POST, request.FILES, instance=profile)
        
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Your profile has been updated successfully!')
            return redirect('user_profile')
        else:
            # Show form errors
            for field, errors in user_form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
            for field, errors in profile_form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = UserProfileForm(instance=profile)
    
    context = {
        'user_form': user_form,
        'profile_form': profile_form,
        'profile': profile
    }
    return render(request, 'user_profile.html', context)

@login_required
@user_passes_test(is_admin)
def admin_user_edit(request, user_id):
    user_to_edit = get_object_or_404(User, id=user_id)
    
    if request.method == 'POST':
    
        username = request.POST.get('username')
        email = request.POST.get('email')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        is_active = request.POST.get('is_active') == 'true'
        is_superuser = request.POST.get('is_superuser') == 'true'
        is_staff = 'is_staff' in request.POST
        
        
        user_to_edit.username = username
        user_to_edit.email = email
        user_to_edit.first_name = first_name
        user_to_edit.last_name = last_name
        user_to_edit.is_active = is_active
        user_to_edit.is_superuser = is_superuser
        user_to_edit.is_staff = is_staff
        user_to_edit.save()
        
        messages.success(request, f'User {user_to_edit.username} updated successfully!')
        return redirect('admin_dashboard')
    
    return render(request, 'admin_user_edit.html', {'user': user_to_edit})

@login_required
@user_passes_test(is_admin)
def admin_user_delete(request, user_id):
    user_to_delete = get_object_or_404(User, id=user_id)
    
    if request.method == 'POST':
        username = user_to_delete.username
        user_to_delete.delete()
        messages.success(request, f'User {username} has been deleted successfully!')
        return redirect('admin_dashboard')
    
    return render(request, 'admin_user_delete.html', {'user': user_to_delete})