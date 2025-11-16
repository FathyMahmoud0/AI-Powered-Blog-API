from django.contrib import admin
from .models import Account

class AccountAdmin(admin.ModelAdmin):
    list_display = ('first_name','last_name' , 'email' ,'phone' ,'created_at')
    list_display_links =  ('first_name','last_name' , 'email' )
    search_fields =  ('first_name','last_name' , 'email' )

admin.site.register(Account ,AccountAdmin )
