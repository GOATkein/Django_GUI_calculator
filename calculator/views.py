import math
from django.shortcuts import render

def calculator_view(request):
    result = None
    expression = ""
    
    if 'history' not in request.session:
        request.session['history'] = []

    history = request.session['history']

    if request.method == "POST":
        expression = request.POST.get('expression')

        try:
            if "sqrt" in expression:
                num = float(expression.replace("sqrt", ""))
                result = math.sqrt(num)

            elif "^" in expression:
                base, power = expression.split("^")
                result = math.pow(float(base), float(power))

            elif "%" in expression:
                num1, num2 = expression.split("%")
                result = (float(num1) / 100) * float(num2)

            else:
                result = eval(expression)

            history.append(f"{expression} = {result}")
            request.session['history'] = history[-10:]  # keep last 10

        except:
            result = "Error"

    return render(request, 'calculator.html', {
        'result': result,
        'expression': expression,
        'history': history[::-1]
    })