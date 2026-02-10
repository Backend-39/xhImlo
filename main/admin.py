from django.contrib import admin
from .models import *

class IncorrectInline(admin.StackedInline):
    model=Incorrect

@admin.register(Correct)
class CorrectAdmin(admin.ModelAdmin):
    list_display=("id","word")
    list_display_links=("id","word")
    search_fields=("word",)
    inlines=(IncorrectInline,)

@admin.register(Incorrect)
class IncorrectAdmin(admin.ModelAdmin):
    list_display=("id","incorrect_word","correct_word")
    list_display_links=("id","incorrect_word")
    search_fields=("incorrect_word","correct_word")
    

