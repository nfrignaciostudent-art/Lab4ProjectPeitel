from django.shortcuts import render, redirect
from .models import UserRegistration

# 1. Login View
def login_view(request):
    if request.method == 'POST':
        # Get data from html form
        e = request.POST['email']
        p = request.POST['password']

        try:
            # Check if user exists in database
            user = UserRegistration.objects.get(email=e, password=p)
            
            # Save user in session (This logs them in)
            request.session['user_id'] = user.id
            return redirect('user_list')
            
        except UserRegistration.DoesNotExist:
            # If wrong password, show error
            return render(request, 'login.html', {'error': 'Invalid email or password'})

    return render(request, 'login.html')

# 2. User List View (Protected)
def user_list_view(request):
    # Check if user is logged in
    if 'user_id' not in request.session:
        return redirect('login') # Kick them back to login if not logged in

    # Get all users
    data = UserRegistration.objects.all()
    return render(request, 'user_list.html', {'users': data})

# 3. Logout View
def logout_view(request):
    request.session.flush() # Delete the session
    return redirect('login')