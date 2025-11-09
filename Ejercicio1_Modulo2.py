class Componente:
    def __init__(self, numero_serie, tipo, costo):
        self.numero_serie = numero_serie
        self.tipo = tipo
        self.costo = costo
        self.historial_revisiones = []
        self.esta_activo = True
        
c1 = Componente('MTR-1001','Motor',550.75)
c2 = Componente('SNR-2050','Sensor',80.20)
c1.historial_revisiones.extend(['19/08/2025','19/09/2025'])
c2.esta_activo = False
print(f''' Componente 1
        Numero de serie | {c1.numero_serie}
        Tipo de componente | {c1.tipo}
        Costo | {c1.costo}
        Historial de revisiones | {c1.historial_revisiones}
        Activo | {c1.esta_activo}\n''')
print(f''' Componente 2
        Numero de serie | {c2.numero_serie}
        Tipo de componente | {c2.tipo}
        Costo | {c2.costo}
        Historial de revisiones | {c2.historial_revisiones}
        Activo | {c2.esta_activo}''')