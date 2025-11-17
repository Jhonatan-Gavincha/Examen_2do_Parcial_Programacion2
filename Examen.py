#Nombre: Jhonatan Pongo Gavincha
#CI: 11094647
#lic.Felipez

class Persona:
    def __init__(self, nombre, edad, peso):
        self.nombre = nombre
        self.edad = edad
        self.peso = peso

class Cabina:
    def __init__(self, nroCabina):
        self.nroCabina = nroCabina
        self.personasAbordo = []

    def agregarPersona(self, p):
        if len(self.personasAbordo) >= 10:
            return False
        total_peso = sum(x.peso for x in self.personasAbordo)
        if total_peso + p.peso > 850:
            return False
        self.personasAbordo.append(p)
        return True
    
class Linea:
    def __init__(self, color):
        self.color = color
        self.cabinas = []

    def agregarPersona(self, persona):
        if len(self.cabinas) == 0:
            self.agregarCabina()
        cabina = self.cabinas[0]
        return cabina.agregarPersona(persona)
    
    def agregarCabina(self):
        nro = len(self.cabinas) + 1
        nueva = Cabina(nro)
        self.cabinas.append(nueva)
        
class MiTeleferico:
    def __init__(self):
        self.lineas = []
        self.cantidadIngresos = 0.0

    def agregarLinea(self, color):
        l = Linea(color)
        self.lineas.append(l)

    def agregarCabina(self, colorLinea):
        for l in self.lineas:
            if l.color == colorLinea:
                l.agregarCabina()

    def agregarPersona(self, colorLinea, persona):
        for l in self.lineas:
            if l.color == colorLinea:
                agregado = l.agregarPersona(persona)
                if agregado:
                    if persona.edad < 25 or persona.edad > 60:
                        self.cantidadIngresos += 1.5
                    else:
                        self.cantidadIngresos += 3
                return agregado
        return False
    
    def verificarReglas(self):
        for linea in self.lineas:
            for cab in linea.cabinas:
                if len(cab.personasAbordo) > 10:
                    return False
                if sum(p.peso for p in cab.personasAbordo) > 500:
                    return False
        return True
    
    def ingresoTotal(self):
        return self.cantidadIngresos

    def lineaMasIngresoRegular(self):
        ingresos_por_linea = {}
        for linea in self.lineas:
            total = 0
            for cabina in linea.cabinas:
                for p in cabina.personasAbordo:
                    if 25 <= p.edad <= 60:
                        total += 3
            ingresos_por_linea[linea.color] = total
        if not ingresos_por_linea:
            return None
        return max(ingresos_por_linea, key=ingresos_por_linea.get)
    
mi = MiTeleferico()
mi.agregarLinea("Rojo")
mi.agregarCabina("Rojo")
p1 = Persona("Ana", 20, 50)
p2 = Persona("Luis", 30, 60)
p3 = Persona("Mario", 70, 55)
mi.agregarPersona("Rojo", p1)  
mi.agregarPersona("Rojo", p2) 
mi.agregarPersona("Rojo", p3)  
print("Ingreso total:", mi.ingresoTotal())
print("Línea más ingreso regular:", mi.lineaMasIngresoRegular())

