from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model, login, logout, authenticate
from django.core.mail import EmailMessage
 
from .forms import UserForm, TestimonyForm
from .models import User, Testimony

User = get_user_model()


import random
import string

def generate_password_code():
    numeric_part = ''.join(random.choices(string.digits, k=4))
    password_code = f"JSD-{numeric_part}"
    return password_code

def logout_user(request):
    logout(request)
    return redirect("admin")

def login_user(request):
    title = 'Login'
    error = ''
    if request.method == 'POST':
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            next_url = request.GET.get('next', None)
            if next_url:
                return HttpResponseRedirect(next_url)
            else:
                return redirect('admin')
        else:
            error = "Le mot de passe ou le nom d'utilisateur est incorrect"

    return render(request, 'user/connexion.html', {'error':error, 'title':title})

# Forget password view
def forget_password(request):
    title = 'Forget Password'
    submitted = False
    error = ''
    """
    if request.method == 'POST':
        email = request.POST.get("email")
        try:
            user = User.objects.get(email=email)
            new_password = generate_password_code()
            user.set_password(new_password)
            user.save()
            
            # Envoyer un email à l'utilisateur
            email_subject = 'Votre nouveau mot de passe'
            email_message = f"Votre nouveau mot de passe est : {new_password}. Veuillez vous connecter avec ce nouveau mot de passe et pensez à le changer après la connexion. Merci!"
            # email = EmailMessage(email_subject, email_message, from_email='codega@codegrowthalive.com', to=[email])
            # email.send()
            
            submitted = True
            
            error = "Le nouveau mot de passe a été envoyé à votre adresse e-mail."
            return render(request, 'user/connexion.html', {'error': error, 'submitted': submitted,  'title': title})
        except User.DoesNotExist:
            error = "L'e-mail n'est pas correct."
            
    """
        
    return render(request, 'user/connexion.html', {'error': error, 'submitted': submitted, 'title': title})

def create_user(request):
    title = 'Create'
    error = ''
    submitted = False
    if request.method == 'POST':
        form = UserForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            submitted = True
            return redirect('admin_user', id=user.id)
    else:
        form = UserForm()
    
    return render(request, 'admin/users.html', {'form': form, 'submitted': submitted, 'title': title})

def admin_users(request):
    title = 'Users'
    users = User.objects.all()
    return render(request, 'admin/users.html', {'users': users, 'title': title})

def admin_user(request, id):
    title = 'User'
    user = User.objects.get(id=id)
    return render(request, 'admin/users.html', {'user': user, 'title': title})

def delete_user(request, id):
    user = User.objects.get(id=id)
    user.delete()
    return redirect('admin_users')

def update(request, id):
    title = 'Update'
    submitted = False
    user = User.objects.get(id=id)
    
    if request.method == "POST":
        form = UserForm(request.POST, request.FILES, instance=user)
        if form.is_valid():
            user = form.save()
            submitted = True
            return redirect('admin_user', id=user.id)
    else:
        form = UserForm(instance=user)
        if 'submitted' in request.GET:
            submitted = True
    
    return render(request, 'admin/users.html', {'form': form, 'submitted': submitted, 'title': title})

def change_password(request):
    error = ''
    title = 'Change Password'
    submitted = False
    if request.method == 'POST':
        user = request.user
        password = request.POST.get("old_password")
        new_password = request.POST.get("new_password")
        confirm_password = request.POST.get("confirm_password")
        if confirm_password == new_password:
            if user.check_password(password):
                user.set_password(new_password)
                user.save()
                submitted = True
                return redirect('admin_user', id=user.id)
            else:
                error = "Ce n'est pas votre mot de passe !"
        else:
            error = 'Les deux mots de passe doivent être le même !'
            
    context = {'error': error, 'title': title, 'submitted':submitted}
    
    return render(request, 'admin/users.html', context)


def testimonies(request):
    title = 'Testimonies'
    testimonies = Testimony.objects.all()
    return render(request, 'admin/testimonies.html', {'testimonies': testimonies, 'title': title})

def testimony(request, id):
    title = 'Testimony'
    testimony = Testimony.objects.get(id=id)
    return render(request, 'admin/testimonies.html', {'testimony': testimony, 'title': title})

def validate_testimony(request, id):
    testimony = Testimony.objects.get(id=id)
    testimony.validate = True
    testimony.save()
    return redirect('admin_testimonies')

def delete_testimony(request, id):
    testimony = Testimony.objects.get(id=id)
    testimony.delete()
    return redirect('admin_testimonies')

def unvalidate_testimony(request, id):
    testimony = Testimony.objects.get(id=id)
    testimony.validate = False
    testimony.save()
    return redirect('admin_testimonies')

def create_testimony(request):
    title = 'Create'
    error = ''
    submitted = False
    if request.method == 'POST':
        form = TestimonyForm(request.POST)
        if form.is_valid():
            user = form.save()
            submitted = True
            return redirect('admin_testimony', id=user.id)
    else:
        form = TestimonyForm()
    
    return render(request, 'admin/testimonies.html', {'form': form, 'submitted': submitted, 'title': title})