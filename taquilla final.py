
import re


def taquilla():
    print("===REGISTROS DE TAQUILLA===")
    #ingresar funcion,sala,capacidad,entradas vendidas, precio y fecha
    while True:
        fecha = input("introduzca la fecha de inicio (dd/mm/aaaa):").strip()
        if not fecha:
            print("ingrese fecha para iniciar el resgistro")
            continue
        if not re.fullmatch(r"^\d{2}/\d{2}/\d{4}$", fecha):
            print("Fecha inválida. ejemplo:03/12/2026")
            continue
        break
    print("Formato válido")

    while True:
            funcion = input("Ingrese el nombre de la función: ").strip().lower()
            if funcion:
                break
            print("Debe ingresar el nombre de la función.")
    
    while True:
        sala = input("Ingrese la sala: ").strip().lower()
        if sala:
            break
        print("Debe ingresar una sala.")
    
    while True:
        capacidad = input("Capacidad de la sala (1 a 30): ").strip()
    
        if not capacidad.isascii() or not capacidad.isdigit():
            print("Ingrese solo números del 1 al 30.")
            continue
    
        capacidad = int(capacidad)
        if 1 <= capacidad <= 30:
            break
        print("La capacidad debe estar entre 1 y 30.")
    while True:
        entradas_vendidas = input("cuantas entradas compraras: ")
        
        if not entradas_vendidas.isdigit() and entradas_vendidas <= capacidad:
            print(f"ingrese un numero dentro de la capacidad")
            continue
    

            

                    
        



                
        
            
    
taquilla()