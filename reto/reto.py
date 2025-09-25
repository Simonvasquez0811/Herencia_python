print("=== PROGRAMA: JERARQUÍA DE PRODUCTOS ===\n")

# Clase base Producto
class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
        
        
        
    
    def mostrar_info(self):
        return f"Producto: {self.nombre}, Precio: ${self.precio}, Stock: {self.stock} unidades"
        
    
    def hay_stock(self):
       return self.stock > 0
        

# Clase Alimento que hereda de Producto
class Alimento(Producto):
    def __init__(self, nombre, precio, stock, fecha_caducidad):
       super().__init__(nombre,precio,stock)
       self.fecha_caducidad = fecha_caducidad
        
    
    def mostrar_info(self):
        return f"Alimento: {self.nombre}, Precio: ${self.precio}, Stock: {self.stock} unidades, Caduca el: {self.fecha_caducidad}"
        


# Clase Electronico que hereda de Producto
class Electronico(Producto):
    def __init__(self, nombre, precio, stock, garantia):
         super().__init__(nombre,precio,stock)
         self.garantia = garantia
        
    
    def mostrar_info(self):
        return super().mostrar_info() + f", Garantia: {self.garantia} meses"
        


# === CREACIÓN Y PRUEBA DE INSTANCIAS ===
print("=== CREANDO PRODUCTOS ===")

# Crear una instancia de Producto genérico
producto_1= Producto("Tubo PVC",9000,2)



# Crear una instancia de Alimento
alimento_1= Alimento("manzana",3000,0,"2024-12-31")


# Crear una instancia de Electronico
electronico_1= Electronico("televisor",15000000,5,24)


print("\n=== INFORMACIÓN DE PRODUCTOS ===")

# Mostrar información del producto genérico
print(producto_1.mostrar_info())


# Mostrar información del alimento
print(alimento_1.mostrar_info())


# Mostrar información del electrónico
print(electronico_1.mostrar_info())


print("\n=== VERIFICANDO STOCK ===")

# Verificar stock de cada producto
print(f"¿Hay stock de {producto_1.nombre}? {'Sí' if producto_1.hay_stock() else 'No'}")
print(f"¿Hay stock de {alimento_1.nombre}? {'Sí' if alimento_1.hay_stock() else 'No'}")
print(f"¿Hay stock de {electronico_1.nombre}? {'Sí' if electronico_1.hay_stock() else 'No'}")
