# Cifrado Cesar

## ¿Qué es el Cifrado Cesar?
El Cifrado Cesar es una técnica de encriptación que, dada una cadena de caracteres, desplaza dentro del alfabeto `N` veces a la derecha cada una de las letras que la componen. Considerando esto, el Cifrado Cesar hace parte de una sub-familia de técnicas llamada "Técnicas de Sustitución." [^1].

## ¿Cómo funciona el Cifrado Cesar?
El encripado y desencriptado mediante el Cifrado Cesar se puede entender mediante una función así:

- Encriptado: `En(L) = (L+N)mod26`
- Desencriptado: `Des(L) = (L-N)mod26`

donde `L` es una letra del alfabeto y `N` es el número de posiciones que se desea desplazar.

### ¿Cómo lo implementamos en código?
Para poder implementar en código el Cifrado Cesar debemos usar el código ASCII[^2], que representa algunos signos y caracteres en mayúscula y minúsculas del alfabeto inglés como números enteros ordinales. Para pasar cada caracter a su respectivo número usamos la función `ord()` y el proceso inverso lo hacemos con la función `chr()`.

Es importante considerar que el alfabeto en mayúscula empieza por `ord('A') = 65` y el alfabeto en minúscula empieza por `ord('a') = 97`

Teniendo en cuenta lo anterior, el algorirmo propuesto tiene estas 3 condiciones previas:
- Si es un número, lo dejamos tal cual y en la cadena resultante sigue apareciendo el mismo número.
- Si es una letra mayúscula, el valor dado al ejecutar `ord(L)` le restamos el número de 'A' `A = 65`
- Si es una letra minúscula, el valor dado al ejecutar `ord(L)` le restamos el número de 'a' `a = 97`

Se necesita restar estos valores para poder empezar desde la posición que ocupa `L` en la lista del alfabeto numerada del 1 al 26 indistintamente de si es mayúscula o minúscula:

- `A/a = 1`
- `B/b = 2`
- `...`
- `Y/y = 25`
- `Z/z = 26`

y así desplazar la letra el número de posiciones necesarias.

- Se usa `mod26` cuando el desplazamiento de una letra es mayor a 26, por ejemplo:
    ```py
        L = 'S'
        key = 13
        res = ord(L) - ord('A') + key # Res = 31
    ```
    En este caso, el valor resultante es **31**, que es mayor a 26, y por lo tanto no tiene un equivalente en el alfabeto. En este caso, le aplicamos el módulo `31 % 26 = 5` y el 5, que nos da como resultado, es la letra del alfabeto que cifra la 'S' usando '13' como llave.

### ¿Cómo implementar en código el desencriptado?
En la práctica, para evitar trabajar con negativos, podemos aprovechar que el alfabeto es finito para hacer lo siguiente: si una cadena `L` la encripto con una llave `K`, para desencriptarla puedo pensar el alfabeto como un ciclo, luego puedo usar el complemento a 26 de la llave para obtener la nueva llave  `new_key = 26 - key`. De esta forma puedo saber cuál es el la letra que original, pensando en encriptar la que tengo.

## Ejemplos de Ejecución
Para hacer los ejemplos de ejecución vamos a usar el estándar ROT13 (Rotate by 13), es decir, que la llave a usar será 13.

### Ejemplo 1
- Cadena sin Cifrar: Call Me Tomorrow
- Cadena Cifrada: Pnyy Zr Gbzbeebj
- Imagen de Ejecución:
    
    ![Ejemplo 1](Ejemplos/Ejemplo1.png)

### Ejemplo 2
- Cadena sin Cifrar: Go To Valley
- Cadena Cifrada: Tb Gb Inyyrl
- Imagen de Ejecución:
    
    ![Ejemplo 2](Ejemplos/Ejemplo2.png)

### Ejemplo 3
- Cadena sin Cifrar: See You Later
- Cadena Cifrada: Frr Lbh Yngre
- Imagen de Ejecución:
    
    ![Ejemplo 3](Ejemplos/Ejemplo3.png)

### Ejemplo 4
- Cadena sin Cifrar: Secret Message
- Cadena Cifrada: Frperg Zrffntr
- Imagen de Ejecución:
    
    ![Ejemplo 4](Ejemplos/Ejemplo4.png)

### Ejemplo 1
- Cadena sin Cifrar: Meet Me At Noon
- Cadena Cifrada: Zrrg Zr Ng Abba
- Imagen de Ejecución:
    
    ![Ejemplo 5](Ejemplos/Ejemplo5.png)

[^1]: Wickramasinghe, S. (2024, 3 de septiembre). [The Caesar Cipher, Explained](https://www.splunk.com/en_us/blog/learn/caesar-cipher.html). Splunk Blogs.
[^2]: IBM. (2025, 15 de diciembre). [Otros caracteres ASCII](https://www.ibm.com/docs/es/aix/7.2.0?topic=characters-other-ascii). Documentación de IBM.
