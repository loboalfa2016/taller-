tasks = {}
def add():
    n = 0
    while True:
        tasks[n]= []
        tasks[n].append(input("ingrese el titulo de la tarea: "))
        tasks[n].append(input("ingrese la descripcion de la tarea: "))
        tasks[n].append(int(input("ingrese la prioridad de la tarea entre 1 y 5: ")))
        while True:
            if tasks[n][2] < 1 or tasks[n][2] > 5:
                print("ingrese una opcion valida")
                tasks[n][2] = int(input("ingrese la prioridad de la tarea entre 1 y 5: "))
            else: 
                break
        tasks[n].append(int(input("ingrese el estado de la tarea entre 1 y 3 donde 1 es (To do) 2 es (In Process) 3 es (Done) ")))
        while True:
            if tasks[n][3] < 1 or tasks[n][3] > 3:
                print("ingrese una opcion valida")
                tasks[n][3] = int(input("ingrese el estado de la tarea entre 1 y 3 donde 1 es (To do) 2 es (In Process) 3 es (Done) "))
            else: 
                break
        n+=1
        continuar = input("¿Desea agregar otra tarea? (s/n): ")
        if continuar.lower() != 's':
            break 


        print("hols mundo")
