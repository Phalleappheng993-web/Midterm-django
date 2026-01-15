from django.shortcuts import render, redirect
from django.contrib import messages

# Create your views here.

def customer_list(request):
    customers = request.session.get('customer_list', [])
    return render(request, 'customer/list.html', {'customers': customers})

def customer_add(request):
    if request.method == "POST":
        name = request.POST.get('cust_name')
        customers = request.session.get('customer_list', [])
        customers.append({'name': name})
        request.session['customer_list'] = customers
        messages.success(request, "Customer added successfully!")
        return redirect('customer_list')
    return render(request, 'customer/add.html')

def customer_edit(request, index):
    customers = request.session.get('customer_list', [])
    try:
        current_cust = customers[index]
    except IndexError:
        return redirect('customer_list')

    if request.method == "POST":
        new_name = request.POST.get('cust_name')
        customers[index]['name'] = new_name
        request.session['customer_list'] = customers
        messages.info(request, "Customer details updated!")
        return redirect('customer_list')

    return render(request, 'customer/edit.html', {'customer': current_cust})

def customer_delete(request, index):
    customers = request.session.get('customer_list', [])
    if 0 <= index < len(customers):
        del customers[index]
        request.session['customer_list'] = customers
        messages.info(request, "Customer removed.")
    return redirect('customer_list')