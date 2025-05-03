import random as rd
from django.shortcuts import render

def calculator(request):
    num1 = rd.randint(1, 10)
    num2 = rd.randint(1, 10)
    correct_answer = num1 + num2
    message = None
    is_correct = None

    if request.method == "POST":
        num1 = int(request.POST.get('num1'))
        num2 = int(request.POST.get('num2'))
        user_answer = int(request.POST.get('user_answer', 0))
        correct_answer = num1 + num2

        if user_answer == correct_answer:
            is_correct = True
            message = 'Правильна відповідь!'
        else:
            is_correct = False
            message = f'Неправильно. Правильна відповідь: {correct_answer}'

    context = {
        'num1': num1,
        'num2': num2,
        'correct_answer': correct_answer,
        'message': message,
        'is_correct': is_correct
    }
    return render(request, 'convertor/convertor.html', context)