Gestión de mascotas en Python

Nombre completo del estudiante: Edison Vinicio Murillo Ruales

Ambos programas solicitan por teclado el nombre, la especie y la edad de dos mascotas. Después de cada registro muestran una ficha con los datos y el sonido. Si la especie no tiene un sonido definido, la ficha indica «sin registrar».

Programación tradicional

En programacion_tradicional/tradicional.py, la función registrar_mascota() devuelve tres valores. El programa los guarda en variables y los pasa a las funciones que muestran la ficha y el sonido.

Programación orientada a objetos

En programacion_poo/mascota.py, la clase Mascota reúne los atributos y los métodos. El archivo main.py crea dos instancias, una por cada vuelta del ciclo, y llama a mostrar_informacion() y hacer_sonido() en cada una.

Ejecución

Desde la carpeta principal del proyecto, ejecuta cada programa con Python 3.

python programacion_tradicional/tradicional.py
python programacion_poo/main.py

Reflexión

Al comparar las dos soluciones, observé que la diferencia principal está en cómo se relacionan los datos con las acciones. En la versión tradicional debo pasar el nombre, la especie y la edad en el orden correcto a la función que imprime la ficha. Para un registro pequeño, este recorrido es fácil de seguir.

En la versión orientada a objetos, cada mascota conserva sus datos. Al llamar a mascota.hacer_sonido(), el programa principal deja que la clase determine el sonido según la especie. Este es un ejemplo de abstracción. Si quisiera agregar un sonido para un loro, podría modificar ese método sin cambiar la forma en que se usa desde main.py.
