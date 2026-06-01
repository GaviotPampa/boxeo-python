from boxeador import Boxeador

def realizar_turno(atacante, defensor):
    print(f"\n>>> Turno de {atacante.nombre} contra {defensor.nombre}")
    
    opc_def = input(f"\n{defensor.nombre} ({defensor.nivel_fuerza} pts), elige defensa (1: Rostro, 2: Mentón, 3: Costado): ")
    if opc_def == "1": defensor.cubrir_rostro()
    elif opc_def == "2": defensor.cubrir_menton()
    else: defensor.cubrir_costado()

    opc_atk = input(f"{atacante.nombre}, elige ataque (1: Jab, 2: Uppercut, 3: Gancho): ")
    if opc_atk == "1": atacante.jab(defensor)
    elif opc_atk == "2": atacante.uppercut(defensor)
    else: atacante.gancho(defensor)
    
    print(f"Estado final -> {defensor.nombre} tiene {defensor.nivel_fuerza} pts.")

def main():
    b1 = Boxeador("Mike", 10)
    b2 = Boxeador("Rocky", 10)
    round_actual = 1

    print("¡BIENVENIDOS A LA VELADA DE BOXEO!")
    input("Presiona Enter para comenzar el combate...")

    while b1.nivel_fuerza > 0 and b2.nivel_fuerza > 0:
        print(f"\n================ ROUND {round_actual} ================")
        
        realizar_turno(b1, b2)
        if b2.nivel_fuerza <= 0: break
        
        realizar_turno(b2, b1)
        if b1.nivel_fuerza <= 0: break
        
        if abs(b1.nivel_fuerza - b2.nivel_fuerza) <= 1:
            print("\n¡Esto está muy parejo! La pelea puede ser para cualquiera.")
        
        round_actual += 1

    print(f"\n¡Combate finalizado en el round {round_actual}!")
    print(f"Puntaje Final -> {b1.nombre}: {b1.nivel_fuerza} | {b2.nombre}: {b2.nivel_fuerza}")

if __name__ == "__main__":
    main()