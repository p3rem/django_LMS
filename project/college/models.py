from django.db import models
from django.contrib.auth.hashers import make_password, check_password

# Create your models here.
class student(models.Model):
    name=models.CharField(max_length=50)
    age=models.IntegerField()
    email=models.EmailField()
    dept=models.CharField(max_length=50)
    class Meta:
        db_table="student"
    def __str__(self):
        return self.name
    
class aboutus(models.Model):
    college_name=models.CharField(max_length=100)
    location=models.CharField(max_length=100)
    established_year=models.IntegerField()
    mission=models.TextField()
    vision=models.TextField()
    class Meta:
        db_table="aboutus"

class collegecontact(models.Model):
    phone=models.CharField(max_length=20)
    email=models.EmailField()
    address=models.TextField()
    city=models.CharField(max_length=50)
    state=models.CharField(max_length=50)
    pincode=models.CharField(max_length=10)
    class Meta:
        db_table="collegecontact"

class contactus(models.Model):
    name=models.CharField(max_length=50)
    email=models.EmailField()
    message=models.TextField()
    class Meta:
        db_table="contactus"

class admin(models.Model):
    PRIVILEGE_CHOICES = (
        ('subadmin', 'Sub Admin'),
        ('superadmin', 'Super Admin'),
    )
    
    aname = models.CharField(max_length=50)
    aemail = models.EmailField()
    apassword = models.CharField(max_length=100)
    prev = models.CharField(max_length=20, choices=PRIVILEGE_CHOICES, default='subadmin')
    
    # String-based privileges (new approach - comma-separated list)
    privileges = models.TextField(blank=True, default='', help_text='Comma-separated privileges: students,admins,aboutus,contacts')
    
    # Legacy privilege flags (kept for backward compatibility)
    can_manage_students = models.BooleanField(default=False)
    can_manage_admins = models.BooleanField(default=False)
    can_manage_aboutus = models.BooleanField(default=False)
    can_manage_contacts = models.BooleanField(default=False)
    

    PRIVILEGE_FIELDS = {
        'manage_students': 'can_manage_students',
        'students': 'can_manage_students',
        'manage_admins': 'can_manage_admins',
        'admins': 'can_manage_admins',
        'manage_aboutus': 'can_manage_aboutus',
        'aboutus': 'can_manage_aboutus',
        'manage_contacts': 'can_manage_contacts',
        'contacts': 'can_manage_contacts',
    }

    def has_privilege(self, name: str) -> bool:
        """
        Returns True if this admin has the requested privilege.
        - Super Admins have all privileges.
        - Checks both string-based privileges field and legacy boolean fields.
        - Supported names: 'manage_students'/'students', 'manage_admins'/'admins',
          'manage_aboutus'/'aboutus', 'manage_contacts'/'contacts'.
        Unknown privilege names return False.
        """
        if self.prev == 'superadmin':
            return True
        
        key = (name or '').strip().lower()
        
        # First check string-based privileges (new approach)
        if self.privileges:
            privilege_list = [p.strip().lower() for p in self.privileges.split(',') if p.strip()]
            # Normalize: students -> manage_students
            normalized_key = key if key.startswith('manage_') else f'manage_{key}'
            # Check both formats
            if key in privilege_list or normalized_key in privilege_list:
                return True
            # Also check without 'manage_' prefix
            simple_key = key.replace('manage_', '') if key.startswith('manage_') else key
            if simple_key in privilege_list:
                return True
        
        # Fallback to legacy boolean fields for backward compatibility
        field = self.PRIVILEGE_FIELDS.get(key)
        if field:
            return bool(getattr(self, field, False))
        
        return False
    
    def grant_privilege(self, name: str):
        """
        Grant a privilege by adding it to the privileges string.
        """
        name = name.strip().lower()
        if not name:
            return
        
        privilege_list = [p.strip().lower() for p in self.privileges.split(',') if p.strip()]
        if name not in privilege_list:
            privilege_list.append(name)
            self.privileges = ','.join(privilege_list)
    
    def revoke_privilege(self, name: str):
        """
        Revoke a privilege by removing it from the privileges string.
        """
        name = name.strip().lower()
        if not name:
            return
        
        privilege_list = [p.strip().lower() for p in self.privileges.split(',') if p.strip()]
        if name in privilege_list:
            privilege_list.remove(name)
            self.privileges = ','.join(privilege_list)
    
    def get_privileges_list(self):
        """
        Return the list of all granted privileges.
        """
        if not self.privileges:
            return []
        return [p.strip() for p in self.privileges.split(',') if p.strip()]
    
    def set_password(self, raw_password):
        """
        Set the password using Django's password hashing.
        """
        self.apassword = make_password(raw_password)
    
    def check_password(self, raw_password):
        """
        Check if the provided password matches the stored hash.
        Returns True if password matches, False otherwise.
        """
        return check_password(raw_password, self.apassword)
    
    def save(self, *args, **kwargs):
        """
        Override save to hash password if it's not already hashed.
        """
        # Check if password looks like a hash (starts with common hash prefixes)
        if self.apassword and not self.apassword.startswith(('pbkdf2_', 'bcrypt$', 'argon2$')):
            # Password is plain text, hash it
            self.apassword = make_password(self.apassword)
        super().save(*args, **kwargs)
    
    class Meta:
        db_table="admin"
    
    def __str__(self):
        return f"{self.aname} ({self.get_prev_display()})"

