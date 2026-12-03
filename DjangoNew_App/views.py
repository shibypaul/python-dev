from django.shortcuts import render
from .models import *
from django.http import HttpResponse,HttpResponseRedirect


def home(request):
    return render (request,'home.html')
def about_Us(request):
    return render(request,'about_us.html')
def contact(request):
    return render(request,'contact.html')

def register(request):
    if request.method == 'POST':
        record = Register()
       
        record.name = request.POST.get('name')
        record.address = request.POST.get('address')
        record.phone = request.POST.get('phone')
        record.email = request.POST.get('email')
        record.password = request.POST.get('password')
        
        if Register.objects.filter(email = request.POST.get('email')).exists():
            msg = "Email Already Exists!"
            return render(request,'registration.html',{'msg':msg})
        else:
            record.save()
            return render(request,'login.html')
          #  return HttpResponseRedirect('/login/')
    else:
        return render(request,'registration.html')
    
def login(request):
    if request.method=="POST":
        email=request.POST.get("email")
        password=request.POST.get("password")
        try:
            obj=Register.objects.get(email=email,password=password)            
            if obj:
                request.session['uname'] = email            
                request.session['userid'] = obj.id
                usr = request.session['uname']      
                if obj.email== 'admin@gmail.com' and obj.password == 'admin':
                    return render (request,'admin_Home.html',{'usr':usr})
                else:
                    return render (request,'user_Home.html',{'usr':usr})
            else:
                msg ="Invalid User"
                #return HttpResponse("Invalid User")
                return render (request,'login.html',{'msg':msg})                
        except:
            msg ="Invalid User"            
            #return HttpResponse("Invalid User")
            return render (request,'login.html',{'msg':msg})
    return render (request,'login.html')

def displayUser(request):
    rd = Register.objects.all()
    return render (request,'display.html',{'r':rd})

def user_Home(request):
    usr = request.session['uname']          
    return render (request,'user_Home.html',{'usr':usr})


def user_AddContact(request):
    usr = request.session['uname']            
    if request.method == 'POST':
        record = Contacts()
        record.regid_id = request.session['userid']
        record.contactname = request.POST.get('name')
        record.contactphone = request.POST.get('phone')
        record.contactemail = request.POST.get('email')
        record.save()
        msg = "New Contact Saved."
        return render(request,'user_Add_Contact.html',{'msg':msg,'usr':usr})
    else:
        return render (request,'user_Add_Contact.html',{'usr':usr})

def user_Search(request):
    usr = request.session['uname']
    uid = request.session['userid']              
                
    if request.method == 'POST':
        n = request.POST.get('name').strip()
        rd = Contacts.objects.filter(contactname__icontains = n,regid_id = uid)
        if rd:
            return render (request,'user_Search.html',{'r':rd,'usr':usr})
        else:
            msg = "No Records Found!"
            return render (request,'user_Search.html',{'usr':usr,'msg':msg})      
    else:
        return render (request,'user_Search.html',{'usr':usr})

def user_ViewContacts(request):
    usr = request.session['uname']  
    uid = request.session['userid']              
    rd = Contacts.objects.filter(regid_id = uid)
    return render(request,'user_ContactView.html',{'r':rd,'usr':usr})

def user_EditContact(request,em):
    usr = request.session['uname']  
    uid = request.session['userid']              
    
    if request.method == 'POST':
        record = Contacts.objects.get(contactemail = em,regid_id = uid)
        record.contactname = request.POST.get('name')
        record.contactphone = request.POST.get('phone')
        record.contactemail = request.POST.get('email')
        record.save()
        msg = "Contact Updated"
        rd = Contacts.objects.all()
        return render(request,'user_ContactView.html',{'r':rd, 'msg': msg,'usr':usr})
    else:
        rd = Contacts.objects.get(contactemail = em)
        return render(request,'user_Edit_Contact.html',{'r':rd,'usr':usr})
    
def user_DeleteContact(request,em):
    usr = request.session['uname']  
    uid = request.session['userid']              
    
    record = Contacts.objects.get(contactemail = em,regid_id = uid)
    record.delete()
    rd = Contacts.objects.all()
    return render(request,'user_ContactView.html',{'r':rd,'usr':usr})

def logout(request):
    request.session['uname'] = None
    request.session['userid'] = None
    return render (request,'home.html')

def Gallery(request):
    usr = request.session['uname']      
    uid = request.session['userid']  
    if request.method == 'POST':
        g = gallery()
        g.regid_id = request.session['userid']
        g.photo=request.FILES['photo']
        g.save()
        rd = gallery.objects.filter(regid_id = uid)
        return render(request,'user_galleryView.html',{'r':rd,'usr':usr})
    else:
        return render(request,'gallery.html',{'usr':usr})

def GalleryView(request):    
    usr = request.session['uname']      
    uid = request.session['userid']  
    rd = gallery.objects.filter(regid_id = uid)
    return render(request,'user_galleryView.html',{'r':rd,'usr':usr})

def changePassword(request):
    usr = request.session['uname']  
    
    if request.method == 'POST':
        oldpass =  request.POST.get('oldp')
        newpass =  request.POST.get('newp')
        confirmpass =  request.POST.get('confirmp')
        record = Register.objects.get(email=usr)
        if record.password == oldpass:
            if newpass == confirmpass:
                record.password = newpass
                record.save()
                msg = "Password Updated"
                return HttpResponseRedirect('/login/')
            else:
                print('hi0')
                msg = "New Password and Confirm Password are not same!"
                return render(request,'user_ChangePassword.html',{'usr':usr,'msg':msg})
        else:
            print('hi')
            msg = "Your old password is wrong!"
            return render(request,'user_ChangePassword.html',{'usr':usr,'msg':msg})
    else:
        print('out')
        return render(request,'user_ChangePassword.html',{'usr':usr})
    
def user_EditProfile(request):
    usr = request.session['uname']  
    uid = request.session['userid']              
    
    if request.method == 'POST':
        record = Register.objects.get(id = uid)
        record.name = request.POST.get('name')
        record.phone = request.POST.get('phone')
        record.address = request.POST.get('address')
        record.save()
        msg = "Profile Updated"
        rd = Register.objects.all()
        return render(request,'user_Home.html',{'r':rd, 'msg': msg,'usr':usr})
    else:
        rd = Register.objects.get(id = uid)
        return render(request,'user_Edit_Profile.html',{'r':rd,'usr':usr})
    
def adminHome(request):
    usr = request.session['uname']          
    return render (request,'admin_Home.html',{'usr':usr})
        
def admin_DeleteUser(request,id):
    usr = request.session['uname']  
    uid = request.session['userid']              
    
    record = Register.objects.get(id = id)
    record.delete()
    rd = Register.objects.all()
    return render(request,'display.html',{'r':rd,'usr':usr})