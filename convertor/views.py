from django.db.models.expressions import result
from django.shortcuts import render
import random
import string

def calculator(request):
    if request.method == "POST":
        length = int(request.POST.get('length'))
        use_lower = request.POST.get('use_lower')
        use_upper = request.POST.get('uppercase')
        use_digits = request.POST.get('digits')
        use_special = request.POST.get('special')

        if length < 8 or length > 64:
            length = 12

        if not any([use_lower, use_upper, use_digits, use_special]):
            use_lower = use_upper = use_digits = True

        chars = ''
        if use_lower:
            chars += string.ascii_lowercase
        if use_upper:
            chars += string.ascii_uppercase
        if use_digits:
            chars += string.digits
        if use_special:
            chars += '!@#$%^&*()'

        password = ''.join(random.choice(chars) for _ in range(length))
        return render(request, 'convertor/convertor.html', {'password': password})
    return render(request,'convertor/convertor.html')





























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