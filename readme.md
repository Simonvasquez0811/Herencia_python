# 📘 HERENCIA EN PYTHON

Este repositorio contiene ejemplos prácticos y un reto final relacionados con **Herencia, `super()` y Sobreescritura de Métodos en Python**.  
Hace parte de la actividad **GA1-220501096-01-AA1-EV06 – Fundamentos de Python: Herencia, Super() y Sobreescritura de Métodos** del programa **ADSO - SENA**.

---

## 📂 Estructura del Proyecto

HERENCIA-PYTHON/
│── ejemplos/ # Ejemplos de herencia en Python
│ ├── animales.py # Ejemplo de sobreescritura de métodos (polimorfismo)
│ ├── herencia_multiple.py # Ejemplo de herencia múltiple y MRO
│ ├── uso_super().py # Ejemplo de uso de super() en constructores
│ └── vehiculo_automovil.py# Ejemplo básico de herencia entre clases
│
│── reto/ # Reto final de la actividad
│ ├── reto.py # Implementación de la jerarquía de productos
│ └── readme.md # Descripción del reto

yaml
Copiar código

---

## 📑 Descripción de los Ejemplos

- **`animales.py`** → Implementa una clase `Animal` y sus subclases (`Perro`, `Gato`, etc.) que sobrescriben el método `hablar()`. Ejemplo de **polimorfismo**.  
- **`herencia_multiple.py`** → Demuestra la **herencia múltiple** y el uso de **MRO (Method Resolution Order)** en Python.  
- **`uso_super().py`** → Muestra cómo utilizar `super()` para invocar métodos de la clase padre en el constructor y otros métodos.  
- **`vehiculo_automovil.py`** → Ejemplo clásico de **clase padre `Vehiculo`** y clase hija `Automovil`.  

---

## 🎯 Reto - Herencia en Python

Se diseñó un sistema para representar diferentes **productos en una tienda**:

- Clase base **`Producto`** con atributos generales (`nombre`, `precio`, `stock`).  
- Clase hija **`Alimento`** que añade `fecha_caducidad` y sobrescribe `mostrar_info()`.  
- Clase hija **`Electronico`** que añade `garantia` y sobrescribe `mostrar_info()`.  

📌 El archivo principal del reto se encuentra en:  
👉 `reto/reto.py`

---
