class Passaro:
    def voar(self):
        print("voando...")

class Pardal(Passaro):
    def voar(self):
        super().voar()

class Avestruz(Passaro):
    def voar(self):
        print("Avestruz não pode voar.")

class Aviao(Passaro):
    def voar(self):
        print("Avião decolando...")

def plano_voo(obj):
    obj.voar()



plano_voo(Pardal())  # Output: voando...
plano_voo(Avestruz()) # Output: Avestruz não pode voar
plano_voo(Aviao()) # Output: Avião decolando...