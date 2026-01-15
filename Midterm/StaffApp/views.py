from django.shortcuts import render, redirect
from django.contrib import messages

# --- LOGIN & DASHBOARD ---

def login_view(request):
    if request.method == "POST":
        name = request.POST.get('name')
        password = request.POST.get('password')
        if name == 'Pheng' and password == '7777':
            request.session['user'] = name
            messages.success(request, f"Welcome {name}!")
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid Credentials")
    return render(request, 'login.html')

def dashboard(request):
    if 'user' not in request.session:
        return redirect('login')
    return render(request, 'dashboard.html')

# --- STAFF CRUD ---

def staff_list(request):
    staff_data = request.session.get('staff_list', [])
    return render(request, 'staff/list.html', {'staff_list': staff_data})

def staff_add(request):
    if request.method == "POST":
        name = request.POST.get('staff_name')
        staff_list = request.session.get('staff_list', [])
        staff_list.append({'name': name})
        request.session['staff_list'] = staff_list # Save to session
        messages.success(request, "Staff added successfully!")
        return redirect('staff_list')
    return render(request, 'staff/add.html')

def staff_edit(request, index):
    staff_list = request.session.get('staff_list', [])
    # Get the specific staff member using the index
    try:
        current_staff = staff_list[index]
    except IndexError:
        return redirect('staff_list')

    if request.method == "POST":
        new_name = request.POST.get('staff_name')
        staff_list[index]['name'] = new_name # Update the data
        request.session['staff_list'] = staff_list # Save back to session
        messages.info(request, "Staff updated successfully!")
        return redirect('staff_list')

    return render(request, 'staff/edit.html', {'staff': current_staff})

def staff_delete(request, index):
    staff_list = request.session.get('staff_list', [])
    if 0 <= index < len(staff_list):
        del staff_list[index]
        request.session['staff_list'] = staff_list
        messages.warning(request, "Staff deleted.")
    return redirect('staff_list')