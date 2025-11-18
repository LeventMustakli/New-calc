import math

expression = ""

def calculate(value, update_display):
    global expression

    if value == "=":
        try:
            expression = str(eval(expression.replace("×", "*").replace("÷", "/")))
        except:
            expression = "Error"
        update_display(expression)

    elif value == "AC":
        expression = ""
        update_display("")

    elif value == "+/-":
        if expression.startswith("-"):
            expression = expression[1:]
        else:
            expression = "-" + expression
        update_display(expression)

    elif value == "√":
        try:
            expression = str(math.sqrt(float(expression)))
            update_display(expression)
        except:
            expression = "Error"
            expression = ""

    else:
        expression += value
        update_display(expression)
