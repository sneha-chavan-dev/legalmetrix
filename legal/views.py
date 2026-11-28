from django.shortcuts import render,redirect
from legal.models import *
from django.contrib import messages

# Create your views here.
def indexpage(request):
    return render(request,"index.html")



def user_register(request):
    return render(request,"user_register.html")

def user_login(request):
    return render(request,"user_login.html")

def user_register_code(request):
    if request.method=="POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        if user.objects.filter(email=email).exists():
            messages.error(request,"This Email ID alredy exist !")
            return redirect("user_login")
        else:
            con = user(name=name,
                       email = email,
                       phone =phone,
                       password =password
                       )
            con.save()
            messages.success(request,"Account has been Created successfully !")
            return redirect("user_login")

def user_login_validation(request):
    email = request.POST.get('email')
    password = request.POST.get('password')
    if request.method=="POST":
        try:
            user_login= user.objects.get(email=email)
            if user_login.password == password:
                request.session['email']=email
                return redirect("user_dashboard")
            else:
                messages.error(request,"Invalid Password")
                return redirect("user_login")
        except user.DoesNotExist:
            messages.error(request,"Invalid Email Id ")
            return render(request,"user_login.html")

def user_dashboard(request):
    if 'email' not in request.session:
        return redirect("indexpage")
    else:
        email = request.session.get('email')
        profile = user.objects.get(email=email)
        total_product = Product.objects.filter(user_email=email).count()
        return render(request,"user_dashboard.html",{'profile':profile,'total_product':total_product})

from django.contrib.auth import logout
def logout_view(request):
    logout(request)
    request.session.flush()
    return redirect("indexpage")

def user_profile(request):
    if 'email' not in request.session:
        return redirect("indexpage")
    else:
        email = request.session.get('email')
        profile = user.objects.get(email=email)
        return render(request,"user_profile.html",{'profile':profile})

def user_profile_code(request):
    email = request.session.get('email')
    profile = user.objects.get(email=email)
    if request.method == "POST":
        profile.name = request.POST.get('name')
        profile.phone = request.POST.get('phone')
        profile.password = request.POST.get('password')
        profile.save()
        messages.success(request,"Profile Details Updated successfully !")
        return redirect("user_profile")


#product analyse code
# product analyse code



# ============================================================
# UPLOAD + PRODUCT ANALYSIS
# ============================================================

def upload_product(request):
    return render(
        request,
        "upload_product.html"
    )



# PRODUCT RESULT



# PRODUCT LIST



def view_history(request):
    if 'email' not in request.session:
        return redirect("indexpage")

    email = request.session.get('email')
    history = Product.objects.filter(user_email=email).order_by('-id')

    return render(request, "view_history.html", {
        'history': history
    })


import ast

def admin_login(request):
    return render(request,"admin_login.html")

def admin_login_validation(request):
    email = request.POST.get('email')
    password = request.POST.get('password')
    if request.method=="POST":
        try:
            admin_login = admin.objects.get(email=email)
            if admin_login.password == password :
                request.session['email'] =email
                return redirect("admin_dashboard")
            else:
                messages.error(request,"Invalid Email Id !")
                return redirect("admin_login")
        except admin.DoesNotExist:
            messages.error(request,"Invalid Passord !")
            return render(request,"admin_login.html")

def admin_dashboard(request):
    if 'email' not in request.session:
        return redirect("indexpage")
    else:
        total_product = Product.objects.all().count()
        total_completed_ocr = Product.objects.filter(ocr_status='completed').count()
        total_pending_ocr = Product.objects.filter(ocr_status='Pending').count()
        total_user = user.objects.all().count()
        product = Product.objects.all().order_by('-created_at')[:4]
        return render(request,"admin_dashboard.html",{'product':product,'total_user':total_user,'total_pending_ocr':total_pending_ocr,'total_product':total_product,'total_completed_ocr':total_completed_ocr})
    
def view_users(request):
    if 'email' not in request.session:
        return redirect("indexpage")
    else:
        profile = user.objects.all().order_by('-created_at')
        return render(request, "view_users.html", {'profile': profile})

def delete_user(request,id):
    con = user.objects.get(id=id).delete()
    return redirect("view_users")
