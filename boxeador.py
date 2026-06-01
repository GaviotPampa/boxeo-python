class Boxeador:
    def __init__(self, nombre, nivel_fuerza):
        self.nombre = nombre
        self.nivel_fuerza = nivel_fuerza
        self.defensa = None # Al inicio no tiene defensa elegida

    # Métodos de defensa
    def cubrir_rostro(self): self.defensa = "CubrirRostro"
    def cubrir_menton(self): self.defensa = "CubrirMenton"
    def cubrir_costado(self): self.defensa = "CubrirCostado"

    # Métodos de ataque
    def jab(self, oponente):
        if oponente.defensa in ["CubrirMenton", "CubrirCostado"]:
            print(f"¡Impacto! {self.nombre} conecta un Jab.")
            self.disminuir_fuerza(oponente, 2)
        else:
            print(f"¡Bloqueado! {oponente.nombre} detuvo el Jab.")

    def uppercut(self, oponente):
        if oponente.defensa in ["CubrirRostro", "CubrirCostado"]:
            print(f"\n¡Impacto! {self.nombre} conecta un Uppercut.")
            self.disminuir_fuerza(oponente, 4)
        else:
            print(f"¡Bloqueado! {oponente.nombre} detuvo el Uppercut.")

    def gancho(self, oponente):
        if oponente.defensa in ["CubrirMenton", "CubrirRostro"]:
            print(f"¡Impacto! {self.nombre} conecta un Gancho.")
            self.disminuir_fuerza(oponente, 1)
        else:
            print(f"¡Bloqueado! {oponente.nombre} detuvo el Gancho.")

    # Lógica de daño y Knockout
    def disminuir_fuerza(self, oponente, nivel):
        oponente.nivel_fuerza -= nivel
        if oponente.nivel_fuerza <= 0:
            oponente.nivel_fuerza = 0
            print(f"El boxeador {oponente.nombre} está knockout!")