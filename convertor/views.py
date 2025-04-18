from django.db.models.expressions import result
from django.shortcuts import render

def calculator(request):
    result = None
    if request.method == 'POST':
        math  = {'add': '+', 'subtract': '-', 'multiply': '*', 'divide': '/'}
        try:
            operation = str(request.POST['operation'])#використовує просту взамодію з словником повертає помилку KeyError якщо не має такого ключа проста взаємодія з словником
            num1 = float(request.POST.get('fraction1',0))#використовує мелод словника .get повертає None  використовується коли поле не обов'якове
            num2 = float(request.POST.get('fraction2',0))
            result = eval(f'{num1} {math[operation]} {num2}')
        except ValueError and KeyError:
            pass
    return render(request,'convertor/convertor.html',{'result':result})





























# def convertor_gef(request):
#     result = None
#     if request.method == 'POST':
#         value = float(request.POST.get('value', 0))
#         unit_type = request.POST.get('unit_type')
#         if unit_type == 'km_to_miles':
#             result = value * 0.621371
#         elif unit_type == 'miles_to_km':
#             result = value * 1.60934
#         elif unit_type == 'kg_to_pounds':
#             result = value * 2.20462
#         elif unit_type == 'pounds_to_kg':
#             result = value * 0.453592
#         elif unit_type == 'c_to_f':
#             result = (value * 9 / 5) + 32
#         elif unit_type == 'f_to_c':
#             result = (value - 32) * 5 / 9
#     return render(request, 'convertor/convertor.html', {'res': result})