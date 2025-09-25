"""
Ejercicio 7: Contador de Palabras
Crea una clase `ContadorTexto` que cuente palabras, caracteres y líneas de un texto dado.
"""
class ContadorTexto:
    def __init__(self, texto):
        self.texto = texto

    def contar_palabras(self):
        return len(self.texto.split())

    def contar_caracteres(self, incluir_espacios=True):
        return len(self.texto) if incluir_espacios else len(self.texto.replace(" ", ""))

    def contar_lineas(self):
        return len(self.texto.splitlines())

# Uso práctico
t = "Hola mundo\nEsta es una prueba"
c = ContadorTexto(t)
print("Palabras:", c.contar_palabras(), "Caracteres:", c.contar_caracteres(False), "Líneas:", c.contar_lineas())
