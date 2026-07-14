 
opcion = 0

productos = {
    'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True, False],
    'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False, False],
    'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
    'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
    'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
    'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False],
} 


stock = {
    'M001': [32990, 12],
    'M002': [9990, 0],
    'M003': [5490, 25],
    'M004': [7990, 5],
    'M005': [11990, 7],
    'M006': [24990, 3],
}


print("========== MENÚ PRINCIPAL ==========")
print("1. Unidades por categoría")
print("2. Búsqueda de productos por rango de precio")
print("3. Actualizar precio de producto")
print("4. Agregar producto")
print("5. Eliminar producto")
print("6. Salir")
print("=====================================")

def seleccionar_opcion():
    while True:
        try:
            opcion = int(input("Seleccione una opcion"))
            if opcion > 0 and opcion <=6:
                return opcion
            else:
                print("Debe seleccionar una opcion")
        except ValueError:
            print("Escoge una opcion valida")



def validar_codigo_nuevo(codigo, productos):
    if not codigo or codigo.strip() == "":
        return False
    return True

def validar_texto(texto):
    if not texto or texto.scrip() == "":
        return False
    return True

def validar_peso(peso):
    try:
        peso = float("Ingrese el peso")
        return peso > 0
    except ValueError:
        return False
    
def validar_s_n(opcion):
    validar = opcion.strip().lower()
    return validar in ['s', 'n']


def validar_precio(precio):
    try:
        precio = int("Ingrese el precio")
        return precio >0
    except ValueError:
        return False
    
    
def validar_unidades(unidades):
    try:
        unidades = int("ingrese las unidades")
        return unidades >= 0
    except ValueError:
        return False 
 



