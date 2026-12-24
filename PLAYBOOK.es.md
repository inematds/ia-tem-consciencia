# Reconstruye el verificador en una carpeta vacía

Vas a armar un programa local que orienta la revisión de afirmaciones sobre la conciencia en la IA. El flujo es fragmento y categoría → preguntas → verificación humana. Usa Git y Python 3.9 o posterior. El programa usa la biblioteca estándar y funciona sin conexión una vez que tienes los archivos.

- conferir.py contiene las preguntas, explica la categoría de evidencia y lee la entrada.
- exemplos/ contiene tres registros ficticios.
- test_conferir.py comprueba el texto que emite el programa y la validación de la entrada.
- docs/debate.md contiene fechas, enlaces y definiciones.

## Cómo armar la lógica

Empieza con la tabla de indicadores del informe que cita la guía. Escribe una tupla con el código y una pregunta concreta para cada propiedad. La función debe marcar cada propiedad como “A verificar”, porque el fragmento por sí solo no aporta mediciones. Deja que quien hace el análisis elija explícitamente la categoría de la evidencia.

Crea un diccionario que asocie relato, comportamento y mecanismo con dos frases. Una explica qué puede respaldar ese tipo de material y la otra indica qué verificar después. En la función conferir, comprueba que el fragmento tenga contenido, selecciona las dos frases y recorre la tabla de indicadores sin inferir estados mentales. Usa argparse para recibir una opción de tipo y leer un archivo o stdin. La [implementación](conferir.py) muestra cada uno de esos bloques.

## Arma y prueba el programa con los archivos completos

1. 🧠 Crea la carpeta y copia los archivos. Sustituye /caminho/ia-tem-consciencia por la ruta absoluta de tu copia del repositorio.

       mkdir -p bancada-consciencia
       cd bancada-consciencia
       origem=/caminho/ia-tem-consciencia
       cp "$origem/conferir.py" "$origem/test_conferir.py" .
       cp -R "$origem/exemplos" "$origem/docs" .
       ls conferir.py test_conferir.py exemplos docs

   La última línea muestra los dos scripts y el contenido de las dos carpetas.

2. ⚙️ Explora el [verificador](conferir.py). Cada par de la tabla INDICADORES contiene el código original y una pregunta en portugués. LEITURAS vincula cada categoría con un paso de verificación. Ejecuta los siguientes comandos.

       python3 -B conferir.py --arquivo exemplos/relato.txt
       python3 -B conferir.py --tipo comportamento --arquivo exemplos/comportamento.txt
       python3 -B conferir.py --tipo mecanismo --arquivo exemplos/mecanismo.txt

   Cada informe muestra la categoría, el siguiente paso de verificación y las preguntas marcadas como “A verificar”.

3. ⚙️ Ejecuta python3 -B -m unittest -v. Comprueba que la última línea diga OK.

## Ejecución y seguimiento

Ejecuta el programa cuando quieras revisar una afirmación. La ficha aparece en la terminal. Para dejar constancia de tu análisis, anota tu respuesta a cada pregunta pertinente y la evidencia que usaste.

## Si el comando falla

Revisa la ruta y la codificación UTF-8. Si la entrada está vacía, agrega la afirmación o elige uno de los ejemplos. Para comparar otro escenario, guarda el registro ficticio por separado y ejecuta las pruebas después de editar las preguntas.
