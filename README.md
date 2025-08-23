Este proyecto en Python permite **crear dueños y sus mascotas**, realizar **revisiones veterinarias**, **alimentarlas** y ejecutar acciones específicas según el tipo de mascota.  
Ideal para practicar **Programación Orientada a Objetos (POO)**, herencia, métodos, validaciones y flujo interactivo por consola.

---

## 📂 Estructura del proyecto

| Archivo | Descripción |
|---------|-------------|
| `animal.py` | Clase base `Animal` con atributos `name`, `age` y `species`. |
| `reto_1.py` | Clase `Fish` con métodos: `swim1()`, `swim2()`, `swim3()`. |
| `reto_2_y_8.py` | Clase `Dog` con métodos: `fetch()`, `compare_age()`. |
| `reto_4.py` | Clase `Cat` con métodos: `sleep()`, `sleep2()`. |
| `reto_5.py` | Clase `Parrot` con método: `talk()`. |
| `reto_6.py` | Clase `Eagle` con método: `fly_high()`. |
| `reto_7.py` | Sistema interactivo: asignar mascotas a dueños y alimentarlas. |
| `reto_9_interactivo.py` | Sistema interactivo con revisión veterinaria. |
| `reto_10.py` | Simulación de migración de aves. |

---

## 🐶 Tipos de mascotas y acciones disponibles

| Mascota | Emoji | Acciones |
|---------|-------|----------|
| Perro (`Dog`) | 🐶 | `fetch()`, `compare_age()` |
| Gato (`Cat`) | 🐱 | `sleep()`, `sleep2()` |
| Pez (`Fish`) | 🐟 | `swim1()`, `swim2()`, `swim3()` |
| Loro (`Parrot`) | 🦜 | `talk()` |
| Águila (`Eagle`) | 🦅 | `fly_high()`, `migrate()` |

---

## ⚡ Características principales

- 🌟 Crear **dueños** y asignarles múltiples mascotas.  
- ✅ Validaciones de entradas: nombre, edad, especie y tipo de mascota.  
- 🩺 Revisión veterinaria interactiva de cada mascota.  
- 🍖 Alimentación automática de todas las mascotas.  
- 🎮 Acciones específicas según el tipo de mascota.  
- 💬 Mensajes claros y manejo de errores para entradas inválidas.

---

## 🚀 Cómo ejecutar

1. Clonar el repositorio:

```bash
git clone https://github.com/jshherrera/retos.git
Entrar a la carpeta del proyecto:

bash
Copiar
Editar
cd retos
Ejecutar un archivo de ejemplo (por ejemplo, reto_9_interactivo.py):

bash
Copiar
Editar
python reto_9_interactivo.py
Seguir las instrucciones en consola para crear dueños, mascotas y realizar revisiones veterinarias.

🎮 Ejemplo de flujo interactivo
markdown
Copiar
Editar
¡Bienvenido al sistema interactivo de revisión veterinaria!

Ingresa el nombre del veterinario: 🩺 Dr. Juan

Ingresa el nombre del dueño (o 'fin' para terminar): Sebastián
¿Deseas agregar una mascota para Sebastián? (s/n): s

Tipos de mascotas disponibles:
1. Dog (Perro)
2. Cat (Gato)
3. Fish (Pez)
4. Parrot (Loro)
5. Eagle (Águila)

Ingresa el número del tipo de mascota: 1
Ingresa el nombre de la mascota: Rex
Ingresa la edad de la mascota (en años): 5
Ingresa la especie de la mascota: Pastor Alemán

¿Deseas agregar otra mascota para Sebastián? (s/n): n

=== Revisión veterinaria ===
Dueño: Sebastián
Dr. Juan está revisando a Rex (Pastor Alemán, 5 años).

Sebastián está alimentando a todas sus mascotas:
- Rex (Pastor Alemán, 5 años) está siendo alimentado.