from django.shortcuts import render, redirect
from django.db.models import Q
from college.models import *
from rest_framework.views import APIView
from rest_framework.response import Response 
from .serializers import *
from rest_framework.decorators import api_view



def login_required_custom(view_func):
    def wrapper(request, *args, **kwargs):
        if 'email' not in request.session:
            return redirect('/college/login?redirect=true')
        return view_func(request, *args, **kwargs)
    return wrapper


def get_current_admin(request):
    """Helper function to get the current admin from session."""
    email = request.session.get('email')
    if email:
        return admin.objects.filter(aemail=email).first()
    return None



def index(request):
    if 'email' not in request.session:
        return redirect('/college/login?redirect=true')
    email = request.session.get('email')
    current_admin = get_current_admin(request)
    return render(request, 'index.html', {
        'email': email,
        'current_admin': current_admin,
    })

@login_required_custom
def register(request):
    # Registration page removed; redirect to students list
    return redirect('studentinfo')

@login_required_custom
def studentinfo(request):
    current_admin = get_current_admin(request)
    success_message = None
    error_message = None

    name = request.GET.get('name', '').strip()
    age = request.GET.get('age', '').strip()
    email = request.GET.get('email', '').strip()
    dept = request.GET.get('dept', '').strip()
    
    if name and age and email and dept:
        # Enforce privilege before creating
        if not (current_admin and current_admin.has_privilege('students')):
            error_message = "You do not have permission to add students."
        else:
            try:
                # Check if student with email already exists
                if student.objects.filter(email=email).exists():
                    error_message = "A student with this email already exists."
                else:
                    student.objects.create(
                        name=name,
                        age=int(age),
                        email=email,
                        dept=dept
                    )
                    success_message = "Student added successfully."
            except ValueError:
                error_message = "Please enter a valid age."
            except Exception as e:
                error_message = f"An error occurred: {str(e)}"

    students = student.objects.all().order_by('name')
    return render(request, 'student.html', {
        'students': students,
        'success_message': success_message,
        'error_message': error_message,
        'current_admin': current_admin,
    })

@login_required_custom
def add_about(request):
    current_admin = get_current_admin(request)
    if not (current_admin and current_admin.has_privilege('aboutus')):
        return redirect('index')
    
    college_name = request.GET.get('college_name', '').strip()
    location = request.GET.get('location', '').strip()
    established_year = request.GET.get('established_year', '').strip()
    mission = request.GET.get('mission', '').strip()
    vision = request.GET.get('vision', '').strip()
    
    error_message = None
    
    if college_name and location and established_year and mission and vision:
        try:
            aboutus.objects.create(
                college_name=college_name,
                location=location,
                established_year=int(established_year),
                mission=mission,
                vision=vision
            )
            return redirect('aboutusinfo')
        except ValueError:
            error_message = "Please enter a valid year."
        except Exception as e:
            error_message = f"An error occurred: {str(e)}"
    
    return render(request, 'add_about.html', {
        'current_admin': current_admin,
        'error_message': error_message,
    })

@login_required_custom
def aboutusinfo(request):
    current_admin = get_current_admin(request)
    if not (current_admin and current_admin.has_privilege('aboutus')):
        return redirect('index')
    aboutusinfo = aboutus.objects.all().order_by('-established_year')
    return render(request, 'aboutus.html', {
        'aboutusinfo': aboutusinfo,
        'current_admin': current_admin
    })

@login_required_custom
def add_college_contact(request):
    current_admin = get_current_admin(request)
    if not (current_admin and current_admin.has_privilege('contacts')):
        return redirect('index')
    
    phone = request.GET.get('phone', '').strip()
    email = request.GET.get('email', '').strip()
    address = request.GET.get('address', '').strip()
    city = request.GET.get('city', '').strip()
    state = request.GET.get('state', '').strip()
    pincode = request.GET.get('pincode', '').strip()
    
    error_message = None
    
    if phone and email and address and city and state and pincode:
        try:
            # Delete existing contact and create new one (only one contact allowed)
            collegecontact.objects.all().delete()
            collegecontact.objects.create(
                phone=phone,
                email=email,
                address=address,
                city=city,
                state=state,
                pincode=pincode
            )
            return redirect('contactusinfo')
        except Exception as e:
            error_message = f"An error occurred: {str(e)}"
    
    return render(request, 'add_college_contact.html', {
        'current_admin': current_admin,
        'error_message': error_message,
    })

@login_required_custom
def contactusinfo(request):
    current_admin = get_current_admin(request)
    if not (current_admin and current_admin.has_privilege('contacts')):
        return redirect('index')
    
    name = request.GET.get('name', '').strip()
    email = request.GET.get('email', '').strip()
    message = request.GET.get('message', '').strip()
    
    if name and email and message:
        try:
            contactus.objects.create(
                name=name,
                email=email,
                message=message
            )
            return redirect('contactusinfo')
        except Exception as e:
            pass  # Silently handle errors for contact form
    
    contactusinfo = contactus.objects.all().order_by('-id')
    collegecontactdetails = collegecontact.objects.all()
    return render(request, 'contactus.html', {
        'contactusinfo': contactusinfo,
        'collegecontactdetails': collegecontactdetails,
        'current_admin': current_admin
    })

@login_required_custom
def add_admin(request):
    current_admin = get_current_admin(request)
    if not (current_admin and current_admin.has_privilege('admins')):
        return redirect('index')
    
    username = request.GET.get('username', '').strip()
    password = request.GET.get('password', '').strip()
    privilege = request.GET.get('privilege', 'subadmin')
    can_manage_students = request.GET.get('can_manage_students') == 'on'
    can_manage_admins = request.GET.get('can_manage_admins') == 'on'
    can_manage_aboutus = request.GET.get('can_manage_aboutus') == 'on'
    can_manage_contacts = request.GET.get('can_manage_contacts') == 'on'
    
    success_message = None
    error_message = None
    
    if username and password:
        if admin.objects.filter(aemail=username).exists():
            error_message = "Admin with this email already exists."
        else:
            try:
                # Build privileges string from checkboxes
                privileges_list = []
                if can_manage_students:
                    privileges_list.append('students')
                if can_manage_admins:
                    privileges_list.append('admins')
                if can_manage_aboutus:
                    privileges_list.append('aboutus')
                if can_manage_contacts:
                    privileges_list.append('contacts')
                privileges_str = ','.join(privileges_list)
                
                # Create admin with hashed password
                new_admin = admin(
                    aname=username.split('@')[0],  # Use first part of email as name
                    aemail=username,
                    apassword=password,  # Will be hashed in save() method
                    prev=privilege,
                    privileges=privileges_str,
                    can_manage_students=can_manage_students,
                    can_manage_admins=can_manage_admins,
                    can_manage_aboutus=can_manage_aboutus,
                    can_manage_contacts=can_manage_contacts
                )
                new_admin.set_password(password)  # Explicitly hash password
                new_admin.save()
                success_message = "Subadmin created successfully."
            except Exception as e:
                error_message = f"An error occurred: {str(e)}"
    
    admins = admin.objects.all().order_by('aname')
    return render(request, 'add_admin.html', {
        'success_message': success_message,
        'error_message': error_message,
        'admins': admins,
        'current_admin': current_admin,
    })

@login_required_custom
def admin_privileges(request):
    current_admin = get_current_admin(request)
    if not (current_admin and current_admin.has_privilege('admins')):
        return redirect('index')
    
    admin_id = request.GET.get('admin_id')
    privilege = request.GET.get('privilege')
    can_manage_students = request.GET.get('can_manage_students') == 'on'
    can_manage_admins = request.GET.get('can_manage_admins') == 'on'
    can_manage_aboutus = request.GET.get('can_manage_aboutus') == 'on'
    can_manage_contacts = request.GET.get('can_manage_contacts') == 'on'
    
    # Update admin privileges if parameters provided
    if admin_id:
        try:
            adm = admin.objects.get(id=admin_id)
            if privilege:
                adm.prev = privilege
            
            # Update boolean fields
            adm.can_manage_students = can_manage_students
            adm.can_manage_admins = can_manage_admins
            adm.can_manage_aboutus = can_manage_aboutus
            adm.can_manage_contacts = can_manage_contacts
            
            # Sync privileges string
            privileges_list = []
            if can_manage_students:
                privileges_list.append('students')
            if can_manage_admins:
                privileges_list.append('admins')
            if can_manage_aboutus:
                privileges_list.append('aboutus')
            if can_manage_contacts:
                privileges_list.append('contacts')
            adm.privileges = ','.join(privileges_list)
            adm.save()
        except admin.DoesNotExist:
            pass
    
    admins = admin.objects.all().order_by('aname')
    return render(request, 'adprev.html', {
        'admins': admins,
        'current_admin': current_admin,
    })

@login_required_custom
def search(request):
    # Search can use GET as it doesn't modify data
    name = request.GET.get('name', '').strip()
    dept = request.GET.get('dept', '').strip()
    results = []
    
    # Get unique names and departments for dropdowns
    all_names = student.objects.values_list('name', flat=True).distinct().order_by('name')
    all_depts = student.objects.values_list('dept', flat=True).distinct().order_by('dept')
    
    if name or dept:
        query = Q()
        if name:
            query &= Q(name=name)
        if dept:
            query &= Q(dept=dept)
        
        results = student.objects.filter(query).order_by('name')
    
    current_admin = get_current_admin(request)
    return render(request, 'search.html', {
        'results': results,
        'name': name,
        'dept': dept,
        'all_names': all_names,
        'all_depts': all_depts,
        'query_made': bool(name or dept),
        'current_admin': current_admin,
    })

def login(request):
    # If user already logged in, redirect to index
    if 'email' in request.session:
        return redirect('/college/index')
    return render(request, 'login.html', {'current_admin': None})

def login_check(request):
    error = None
    email = request.GET.get('email', '').strip()
    password = request.GET.get('password', '').strip()
    
    if email and password:
        try:
            admin_user = admin.objects.filter(aemail=email).first()
            if admin_user:
                # Check password using the model's check_password method
                # First try hashed password check, then fallback to plain text for migration
                if admin_user.check_password(password):
                    request.session['email'] = email
                    return redirect('/college/index')
                # Fallback: check plain text password (for existing data migration)
                elif admin_user.apassword == password:
                    # Migrate to hashed password
                    admin_user.set_password(password)
                    admin_user.save()
                    request.session['email'] = email
                    return redirect('/college/index')
            
            error = "Invalid email or password"
        except Exception as e:
            error = "An error occurred during login. Please try again."
    else:
        error = "Please provide both email and password."
    
    return render(request, 'login.html', {'error': error, 'current_admin': None})

def logout(request):
    if 'email' in request.session:
        del request.session['email']
    return redirect('/college/login')

class reactview(APIView):
    serializer_class=ReactSerializer
    def get(self,request):
        # Get data from all models with IDs
        students = [{'id':detail.id,'email':detail.email,'name':detail.name,'age':detail.age,'dept':detail.dept} for detail in student.objects.all()]
        aboutus_data = [{'id':item.id,'college_name':item.college_name, 'location':item.location, 'established_year':item.established_year, 'mission':item.mission, 'vision':item.vision} for item in aboutus.objects.all()]
        contacts = [{'id':item.id,'phone':item.phone, 'email':item.email, 'address':item.address, 'city':item.city, 'state':item.state, 'pincode':item.pincode} for item in collegecontact.objects.all()]
        contactus_data = [{'id':item.id,'name':item.name, 'email':item.email, 'message':item.message} for item in contactus.objects.all()]
        
        detail = {
            'students': students,
            'aboutus': aboutus_data,
            'collegecontact': contacts,
            'contactus': contactus_data
        }
        return Response(detail)
    
    def post(self,request):
        serializer = ReactSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer)
    
    def delete(self, request):
        import json
        try:
            # Parse JSON from request body for DELETE requests
            body = json.loads(request.body)
            model_type = body.get('model')
            item_id = body.get('id')
        except:
            model_type = request.data.get('model')
            item_id = request.data.get('id')
        
        if not model_type or not item_id:
            return Response({'error': 'Model type and ID required'}, status=400)
        
        try:
            if model_type == 'student':
                obj = student.objects.get(id=item_id)
            elif model_type == 'aboutus':
                obj = aboutus.objects.get(id=item_id)
            elif model_type == 'collegecontact':
                obj = collegecontact.objects.get(id=item_id)
            elif model_type == 'contactus':
                obj = contactus.objects.get(id=item_id)
            else:
                return Response({'error': 'Invalid model type'}, status=400)
            
            obj.delete()
            return Response({'success': True}, status=200)
        except Exception as e:
            return Response({'error': str(e)}, status=404)
        
@api_view(['GET','POST'])
def userfet(request):
    if request.method=='GET':
        data=student.objects.all()
        serializer=StudentSerializer(data,many=True)
        return Response(serializer.data)
    elif request.method=='POST':
        serializer=StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

@api_view(['PUT','DELETE'])
def userins(request,id):
    emp = student.objects.get(id=id)

    if request.method=='PUT':
        serializer=StudentSerializer(emp,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        
    if request.method=='DELETE':
        emp.delete()
        return Response("Deleted")  

