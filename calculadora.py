def operaciones (a, b, op):
    if op == "1":
        return a + b
    elif op == "2":
        return a - b
    elif op == "3":
        if b == 0:
            return 'No se puede dividir por cero'
        return a / b
    elif op == "4":
        return a * b
    else:
        print('respuesta no valida')        

resp = '1'
while resp != '2':
    resp = input('Desa hacer una operacion: [1]si, [2]no: ')
    if resp == '1':
        operacion = input('que operacion quiere hacer: [1]suma, [2]resta, [3]division. [4]multiplicacion: ')
        num1 = float(input('ingresar primer numero: '))
        num2 = float(input('ingresar segundo numero: '))   
        resultado = operaciones (num1, num2, operacion) 
        print(resultado)
    elif resp != '2':
        print('respuesta no valida')