def infijo_a_postfijo(expresion):
    # Definición de precedencias (a mayor valor, mayor prioridad)
    precedencia = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
    asociatividad_derecha = {'^'}
    
    pila = [] # Almacena operadores y paréntesis
    salida = [] # Resultado en notación postfijo
    
    # Remover espacios en blanco para procesar caracteres limpios
    tokens = expresion.replace(" ", "")
    
    for token in tokens:
        # Caso 1: El token es un operando (Letra o Número)
        if token.isalnum():
            salida.append(token)
        
        # Caso 2: Paréntesis de apertura
        elif token == '(':
            pila.append(token)
        
        # Caso 3: Paréntesis de cierre
        elif token == ')':
            while pila and pila[-1] != '(':
                salida.append(pila.pop())
            if pila and pila[-1] == '(':
                pila.pop() # Eliminar el '(' residual
            
        # Caso 4: El token es un operador
        elif token in precedencia:

            while (pila and pila[-1] != '(' and
                   (precedencia[pila[-1]] > precedencia[token] or
                    (precedencia[pila[-1]] == precedencia[token] and token not in asociatividad_derecha))):
               
                salida.append(pila.pop())
            pila.append(token)
                
        # Vaciar los elementos restantes de la pila
    while pila:
        salida.append(pila.pop())
    return "".join(salida)
    
def sal_cuarteto(postfija):
    signos = {'+','-','*','/','^'}
    pila=[]
    cuarteto=[]
    i=1
    for token in postfija:
        if token.isalnum():
            pila.append(token)

        if token in signos:
            cuarteto.append(token)
            cuarteto.append(pila.pop())
            cuarteto.append(pila.pop())
            temp = 'R' +srt(i)
            cuarteto.append(temp)
            pila.append(temp)
            i=i+1

    return cuarteto
    
# Pruebas de ejecución
if __name__ == "__main__":
   
    ejemplo = "A + B * C ^ D - E"
    resultado = infijo_a_postfijo(ejemplo)

    cuarta = sal_cuarteto(resultado)
    print(f"Infijo: {ejemplo} -> Postfijo: {resultado}")

    print ("\nCuartetos: ")
    for j in cuarta:
        print(j)