from django.shortcuts import render
from .models import *

def main_page_view(request):
    search_value=request.GET.get("search","")
    correct_word=None
    incorrect_words=None
    result=None
    search=search_value.lower().strip()
    if search:
        if "x" in search or "h" in search:
            try:
                correct_word=Correct.objects.get(word__iexact=search)
            except:
                incorrect_word=Incorrect.objects.filter(incorrect_word__iexact=search).first()
                if incorrect_word:
                    correct_word=incorrect_word.correct_word
                    incorrect_words=correct_word.incorrect_set.all()
                else:
                    result="Bunday so'z bazada mavjud emas."
            else:
                incorrect_words=correct_word.incorrect_set.all()
        else:
            result="So'z tarkibida h yoki x mavjud emas!"
    if result:
        context={
        "search": search_value,
        "result": result
    }
    else:
        context={
            "search": search_value,
            "correct_word": correct_word,
            "incorrect_words": incorrect_words,
        }
    return render(request,"index.html",context)

