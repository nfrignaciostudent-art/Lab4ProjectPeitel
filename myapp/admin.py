from django.contrib import admin
from .models import UserRegistration

class UserRegistrationAdmin(admin.ModelAdmin):
    # This determines what columns show up in the Admin list view
    list_display = ('first_name', 'last_name', 'email', 'gender', 'date_registered')
    
    # This adds a search bar to search by email or name
    search_fields = ('first_name', 'last_name', 'email')

# Register the model with the customized options
admin.site.register(UserRegistration, UserRegistrationAdmin)