"""
Ejercicio 35: Sistema de Votación
Desarrolla `Candidato`, `Votante`, `Eleccion` con validaciones y conteo de votos.
"""
class Candidato:
    def __init__(self, nombre):
        self.nombre = nombre
        self.votos = 0

class Votante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.voto_emitido = False

class Eleccion:
    def __init__(self):
        self.candidatos = []
        self.votantes = []

    def agregar_candidato(self, candidato):
        self.candidatos.append(candidato)

    def registrar_votante(self, votante):
        self.votantes.append(votante)

    def votar(self, votante, candidato):
        if not votante.voto_emitido:
            candidato.votos += 1
            votante.voto_emitido = True
            return f"{votante.nombre} votó por {candidato.nombre}."
        return "El votante ya ha votado."

# Uso práctico
c1, c2 = Candidato("Ana"), Candidato("Luis")
v1 = Votante("Pedro")
e = Eleccion()
e.agregar_candidato(c1)
e.agregar_candidato(c2)
e.registrar_votante(v1)
print(e.votar(v1, c2))
