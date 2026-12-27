# ¿La IA tiene conciencia?

[![¿La IA tiene conciencia?](guia/assets/banner-es.jpg)](https://inematds.github.io/ia-tem-consciencia/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[Guía de uso](https://inematds.github.io/ia-tem-consciencia/guia/es/) · [Construir desde cero](PLAYBOOK.es.md)

## Qué es

Ves que un chat dice que te extraña y quieres saber qué demuestra eso. Este kit gratuito te ayuda a evaluar afirmaciones sobre la conciencia en la IA. Usa el método Preguntas de Evidencia para distinguir qué escribió la IA, qué hizo en una prueba y qué se observó de su funcionamiento interno. Puedes leer la guía en el navegador y ejecutar el verificador de forma local con Python.

## Pídele a tu IA

> Lee el repositorio, explica cómo distinguir entre lo que la IA dice, su comportamiento y su mecanismo, y ejecuta los ejemplos ficticios con mi autorización. Muéstrame qué conclusión permite sacar la evidencia y qué tendría que verificar todavía.

## Cuánto cuesta

La guía y el kit son gratuitos, y el verificador se ejecuta en tu computadora sin cobro por uso. La IA es opcional: si pegas el pedido listo en la tuya, el uso cuenta para el límite del plan que ya tienes. Si vas a suscribirte a uno, consulta el precio en el sitio oficial.

- **🧠 IA:** Opcional. Lee el kit, muestra cómo ejecutar el ejemplo y ayuda a separar lo que dice la IA, cómo se comporta y cómo funciona. El uso cuenta para el límite de tu plan.
- **⚙️ Programa, sin IA:** El verificador en Python lee el fragmento y muestra 14 preguntas y la siguiente comprobación. Las pruebas también se ejecutan en la computadora, sin gastar IA.

## Qué incluye el kit

Con este kit puedes evaluar una afirmación de que la IA tiene conciencia. Incluye lo siguiente.

- Un verificador local con preguntas basadas en 14 propiedades propuestas en la literatura y un paso de verificación para cada tipo de evidencia.
- Tres ejemplos ficticios para comparar un autorreporte, una prueba de comportamiento y un estudio del mecanismo.
- Una [cronología y un glosario](docs/debate.es.md) para ubicar las investigaciones y entender los términos.
- Un [playbook](PLAYBOOK.es.md) para armar un ejemplo funcional y pruebas para repetir la verificación.

## Tres perspectivas

- Hoja de ruta — recorrido de evaluación en la [guía](https://inematds.github.io/ia-tem-consciencia/guia/es/).
- Playbook — [montaje y verificación desde cero](PLAYBOOK.es.md).
- Kit — verificador, documentación, ejemplos y pruebas de este repositorio.

## Instalación técnica

En una computadora con Git y Python 3.9 o posterior:

    git clone https://github.com/inematds/ia-tem-consciencia.git
    cd ia-tem-consciencia
    python3 -B -m unittest -v
    python3 -B conferir.py --arquivo exemplos/relato.txt

El programa lee un archivo UTF-8 o recibe texto por la entrada estándar con --stdin. La opción predeterminada es --tipo relato. Elige comportamento para los resultados de una prueba o mecanismo para un estudio de las operaciones internas. Si el material combina los tres tipos, ejecuta el verificador por separado para cada evidencia. El [glosario de la ficha](docs/debate.es.md) explica términos como procesamiento recurrente y codificación predictiva. La herramienta comprueba que el fragmento contiene texto y usa la categoría que elegiste. El resultado sirve como guía para que una persona revise el material.

El script usa la biblioteca estándar, mantiene el fragmento en memoria e imprime las indicaciones. La interfaz de línea de comandos (CLI) responde en portugués. Si la entrada está vacía, el archivo es inválido o la opción es desconocida, el programa devuelve el código de salida 2. En Windows, usa py -3 en lugar de python3. Puedes probar el método solo con los ejemplos de la guía.

## El proceso, de principio a fin

1. 🧠 Elige la afirmación y guarda su contexto. Para practicar, abre [el ejemplo ficticio](exemplos/relato.txt).
2. ⚙️ El programa muestra la ficha. Ejecuta python3 -B conferir.py --arquivo exemplos/relato.txt y busca “O que pode sustentar” y “Próxima checagem”.
3. 🧠 Compara con otra categoría. Ejecuta python3 -B conferir.py --tipo mecanismo --arquivo exemplos/mecanismo.txt y fíjate qué datos tendrías que pedirle al autor del supuesto estudio.
4. 🧠 Consulta [la cronología](docs/debate.es.md) y anota, junto a cada indicador pertinente, el material que podría respaldarlo.
5. ⚙️ Para verificar la instalación, ejecuta python3 -B -m unittest -v. Las pruebas comprueban la lista de indicadores, las indicaciones para las tres categorías, que la salida omita el texto original y que el programa rechace una entrada vacía.

## Base científica

La ficha convierte en preguntas las propiedades propuestas por [Butlin y sus colegas (2023), §2.6](https://arxiv.org/html/2308.08708v3). Cada propiedad depende de una teoría y de la calidad de la evidencia. El texto del chat puede documentar lo que se escribió en ese contexto. La existencia de una experiencia subjetiva sigue siendo una pregunta abierta.
