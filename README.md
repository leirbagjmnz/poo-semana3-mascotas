\# Programación Tradicional vs. Programación Orientada a Objetos



\*\*Estudiante:\*\* Jhon Gabriel Jimenez Jimenez

\*\*Asignatura:\*\* Programación Orientada a Objetos - Semana 3



\## Descripción

Sistema pequeño de gestión de mascotas en Python, resuelto con dos enfoques. Ambos registran y muestran el nombre, la especie y la edad.



\- \*\*`programacion\\\_tradicional/tradicional.py`:\*\* usa variables y funciones para registrar y mostrar una mascota.

\- \*\*`programacion\\\_poo/`:\*\* `mascota.py` define la clase `Mascota` con sus atributos y métodos; `main.py` crea dos objetos y ejecuta sus métodos.



\## Cómo ejecutar

```bash

python programacion\\\_tradicional/tradicional.py

python programacion\\\_poo/main.py

```



\## Reflexión

En la programación tradicional los datos y las funciones operan por separado, lo que obliga a almacenar las características de la mascota en variables independientes y pasarlas como parámetros cada vez que se invoca una función. Aunque este enfoque resulta directo y suficiente cuando se resuelve un problema pequeño, la lógica empieza a fragmentarse a medida que aumenta la cantidad de información que debe manipular el programa.
Por el contrario, la programación orientada a objetos permite agrupar tanto los atributos como los métodos dentro de la clase Mascota, logrando que cada objeto conserve su propio estado de manera ordenada. Gracias a la abstracción, el modelo representa únicamente las propiedades y comportamientos que el sistema necesita, de modo que registrar un nuevo animal consiste simplemente en instanciar otro objeto sin duplicar estructuras ni alterar el código existente. Si bien la solución tradicional requiere menos líneas para este ejercicio puntual, la orientación a objetos ofrece una organización mucho más limpia y facilita el mantenimiento y la reutilización cuando el sistema crece hacia múltiples registros o funcionalidades más complejas.
