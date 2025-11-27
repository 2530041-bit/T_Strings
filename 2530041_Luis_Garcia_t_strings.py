# PORTADA

# Alumno: Luis Roberto Garcia Guillen
# Matrícula: 2530041
# Grupo: 1-3

# RESUMEN EJECUTIVO

# Un string en Python es una secuencia inmutable de caracteres.
# La inmutabilidad significa que cualquier modificación genera
# una nueva cadena. Los strings permiten operaciones como:
# concatenación, slicing, búsqueda, reemplazo y formato.
# Es importante validar y normalizar entradas para evitar errores
# y asegurar consistencia en los datos. Este documento contiene
# seis problemas donde se usan operaciones fundamentales de strings,
# validaciones, normalización, y se incluyen casos de prueba.


# BUENAS PRÁCTICAS

# - Los strings son inmutables: cada cambio crea una nueva cadena.
# - Usar strip() y lower() para normalizar entrada antes de validar.
# - Evitar números mágicos; documentar el significado de cada slice.
# - Usar métodos nativos como replace(), split(), join().
# - Primero validar que no esté vacío; luego el formato.
# - Escribir variables con nombres claros y mensajes simples.



# PROBLEMA 1: Formateador de nombre completo

# Descripción:
# Dado un nombre completo, el programa debe limpiar espacios,
# convertirlo a Title Case y generar las iniciales.

# Entradas:
# - full_name (string)

# Salidas:
# - "Formatted name: ..."
# - "Initials: ..."

# Validaciones:
# - No vacío tras strip()
# - Debe contener al menos 2 palabras

# Casos de prueba:
# 1) Normal: "juan carlos tovar"
# 2) Borde: "   ana   tovar "
# 3) Error: "     "

full_name = "juan carlos tovar"  # example input
clean_name = full_name.strip()

if clean_name == "":
    print("Error: invalid input")
else:
    name_parts = clean_name.split()
    if len(name_parts) < 2:
        print("Error: full name must contain at least two words")
    else:
        formatted_name = clean_name.title()
        initials = ".".join([p[0].upper() for p in name_parts]) + "."
        print(f"Formatted name: {formatted_name}")
        print(f"Initials: {initials}")



# PROBLEMA 2: Validador simple de correo

# Descripción (ES):
# Valida que el correo tenga un solo '@', un punto después del '@'
# y que no tenga espacios. Si es válido, muestra el dominio.

# Entradas:
# - email_text (string)

# Salidas:
# - "Valid email: true/false"
# - Si es válido: "Domain: ..."

# Validaciones:
# - No vacío
# - Un solo '@'
# - No espacios
# - Al menos un '.' en el dominio

# Casos de prueba:
# 1) Normal: "user@mail.com"
# 2) Borde: "a@b.co"
# 3) Error: "invalidemail"

email_text = "user@mail.com"
email_text = email_text.strip()

if email_text == "":
    print("Valid email: false")
elif " " in email_text:
    print("Valid email: false")
elif email_text.count("@") != 1:
    print("Valid email: false")
else:
    at_pos = email_text.find("@")
    domain = email_text[at_pos + 1:]
    if "." not in domain:
        print("Valid email: false")
    else:
        print("Valid email: true")
        print(f"Domain: {domain}")



# PROBLEMA 3: Verificador de palíndromos

# Descripción:
# Determina si una frase es palíndroma ignorando espacios y mayúsculas.

# Entradas:
# - phrase (string)

# Salidas:
# - "Is palindrome: true/false"

# Validaciones:
# - No vacío tras strip()
# - Longitud mínima de 3 tras limpiar

# Casos de prueba:
# 1) Normal: "Anita lava la tina"
# 2) Borde: "aba"
# 3) Error: "  "

phrase = "Anita lava la tina"
clean_phrase = phrase.strip()

if clean_phrase == "":
    print("Is palindrome: false")
else:
    normalized = clean_phrase.lower().replace(" ", "")
    if len(normalized) < 3:
        print("Is palindrome: false")
    else:
        reversed_phrase = normalized[::-1]
        print(f"Is palindrome: {normalized == reversed_phrase}")



# PROBLEMA 4: Estadísticas de palabras en una oración

# Descripción:
# Muestra cantidad de palabras, primera, última, más corta y más larga.

# Entradas:
# - sentence (string)

# Salidas:
# - Word count
# - First word
# - Last word
# - Shortest word
# - Longest word

# Validaciones:
# - No vacío
# - Al menos una palabra válida

# Casos de prueba:
# 1) Normal: "hello world from python"
# 2) Borde: " singleword "
# 3) Error: "   "

sentence = "hello world from python"
clean_sentence = sentence.strip()

if clean_sentence == "":
    print("Error: invalid sentence")
else:
    words = clean_sentence.split()
    if len(words) == 0:
        print("Error: invalid sentence")
    else:
        shortest_word = min(words, key=len)
        longest_word = max(words, key=len)

        print(f"Word count: {len(words)}")
        print(f"First word: {words[0]}")
        print(f"Last word: {words[-1]}")
        print(f"Shortest word: {shortest_word}")
        print(f"Longest word: {longest_word}")


# PROBLEMA 5: Clasificador de fortaleza de contraseña

# Descripción:
# Clasifica una contraseña como weak, medium o strong según reglas.

# Reglas usadas:
# - weak: longitud < 8
# - medium: longitud >= 8 y mezcla parcial
# - strong: >= 8 y contiene mayúscula, minúscula, dígito y símbolo

# Entradas:
# - password_input (string)

# Salidas:
# - "Password strength: weak/medium/strong"

# Validaciones:
# - No vacía

# Casos de prueba:
# 1) Normal: "Pass123!"
# 2) Borde: "password1"
# 3) Error: ""

password_input = "Pass123!"
password_input = password_input.strip()

if password_input == "":
    print("Password strength: weak")
else:
    length = len(password_input)

    has_upper = False
    has_lower = False
    has_digit = False
    has_symbol = False

    for ch in password_input:
        if ch.isupper():
            has_upper = True
        elif ch.islower():
            has_lower = True
        elif ch.isdigit():
            has_digit = True
        elif not ch.isalnum():
            has_symbol = True

    if length < 8:
        print("Password strength: weak")
    else:
        if has_upper and has_lower and has_digit and has_symbol:
            print("Password strength: strong")
        else:
            print("Password strength: medium")



# PROBLEMA 6: Formateador de etiquetas de producto

# Descripción:
# Genera una etiqueta de 30 caracteres:
# "Product: <NAME> | Price: $<PRICE>"

# Si es más corta, rellena con espacios.
# Si es más larga, recorta.

# Entradas:
# - product_name (string)
# - price_value (num/string)

# Salidas:
# - "Label: '<30 chars>'"

# Validaciones:
# - Nombre no vacío
# - Precio convertible a número positivo

# Casos de prueba:
# 1) Normal: ("Apple", 12.5)
# 2) Borde: ("ExtremelyLongProductNameHere", 5)
# 3) Error: (" ", "abc")

product_name = "Apple"
price_value = 12.5

product_name = product_name.strip()

if product_name == "":
    print("Error: invalid product name")
else:
    try:
        price_value = float(price_value)
        if price_value <= 0:
            raise ValueError

        label = f"Product: {product_name} | Price: ${price_value}"

        if len(label) > 30:
            label = label[:30]
        else:
            label = label + (" " * (30 - len(label)))

        print(f"Label: '{label}'")

    except:
        print("Error: invalid price")



# CONCLUSIONES

# Los strings son esenciales para manejar datos escritos en casi
# cualquier aplicación. Métodos como strip(), lower() y split()
# permiten limpiar y preparar el texto antes de validarlo.
# Normalizar antes de comparar evita errores y resultados falsos.
# Las validaciones bien diseñadas impiden entradas incorrectas.
# También se observó cómo la inmutabilidad obliga a crear nuevas
# cadenas en cada operación. Slicing y métodos nativos facilitan
# análisis y transformación de texto de forma eficiente.


# REFERENCIAS

# 1) Python documentation — Text Sequence Type (str)
# 2) Real Python — String Manipulation
# 3) W3Schools — Python Strings
# 4) Programiz — Python Strings
# 5) Automate the Boring Stuff with Python — String operations
