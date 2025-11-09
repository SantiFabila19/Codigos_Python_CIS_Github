class Vehiculo:
    def __init__(self, marca, modelo, año):
        self.marca = marca
        self.modelo = modelo
        self.año = año
        self.kilometraje = 0
        self._encendido = False
        
    def arrancar(self):
        if not self._encendido:
            self._encendido = True
            print(f'El {self.marca} {self.modelo} ha arrancado')
        else:
            print('El vehiculo ya estaba en marcha')
            
    def apagar(self):
        if self._encendido:
            self._encendido = False
            print(f'El {self.marca} {self.modelo} se ha apagado')
        else:
            print('El vehiculo ya estaba apagado')
            
    def get_kilometraje(self):
        return self.kilometraje
    
    def mostrar_info_base(self):
        print(f'''Modelo | {self.modelo}
                  Marca | {self.marca}
                  Año | {self.año}''')
        
class Coche(Vehiculo):
    def __init__(self, marca, modelo, año, num_puertas):
        super().__init__(marca, modelo, año)
        self.num_puertas = num_puertas
        
    def conducir(self, km):
        if self._encendido:
            self.kilometraje += km
            print(f'Conduciendo {km} km')
        else:
            print('Error | El coche debe estar arrancado para conducir')
            
class Camion(Vehiculo):
    def __init__(self, marca, modelo, año, capacidad_carga_kg):
        super().__init__(marca, modelo, año)
        self.capacidad_carga_kg = capacidad_carga_kg
        self._carga_actual_kg = 0
        
    def cargar(self, kilos):
        if kilos + self._carga_actual_kg <= self.capacidad_carga_kg:
            self._carga_actual_kg += kilos
            print('Carga exitosa')
        else:
            print('Error | Sobrecarga')
            
    def descargar(self, kilos):
        if kilos <= self._carga_actual_kg:
            self._carga_actual_kg -= kilos
            print('Descarga exitosa')
        else:
            print('Error | Cantidad no valida')
            
    def get_carga_actual(self):
        return self._carga_actual_kg
    
mi_coche = Coche('Ford','Fiesta','2019',4)
mi_camion = Camion('Mercedez','Grande','2010',5000)
mi_coche.conducir(100)
mi_coche.arrancar()
mi_coche.conducir(100)
mi_coche.apagar()
print(f'Kilometraje actual | {mi_coche.get_kilometraje()}')

mi_camion.cargar(3000)
mi_camion.cargar(3000)
mi_camion.descargar(1000)
print(f'Carga actual | {mi_camion.get_carga_actual()}')