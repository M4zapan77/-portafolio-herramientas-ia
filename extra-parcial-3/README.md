# ¿Qué hay en la foto? Clasificación en dos idiomas

**Parcial III · Opción B.** La app conserva las tres predicciones y el tiempo de clasificación de la Práctica 7. Toma la etiqueta inglesa con mayor probabilidad y se la pasa a un segundo modelo. Así se pueden comparar la predicción original y su traducción incluso cuando el nombre en español suena extraño.

| Identificador | Tarea | Licencia según la ficha |
|---|---|---|
| [google/mobilenet_v2_1.0_224](https://huggingface.co/google/mobilenet_v2_1.0_224) | Clasificación de imágenes en categorías de ImageNet | `other` (la ficha no especifica un identificador estándar) |
| [Helsinki-NLP/opus-mt-en-es](https://huggingface.co/Helsinki-NLP/opus-mt-en-es) | Traducción automática del inglés al español | Apache 2.0 |

## Cómo correr la app

Desde la raíz del portafolio y con Python 3.11 o 3.12 instalado, abre Git Bash y ejecuta estos comandos.

```bash
cd extra-parcial-3
py -3.12 -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
python app.py
```

Usa `py -3.11` si instalaste esa versión. Abre la dirección local que imprime Gradio, carga una foto de un objeto y pulsa **Submit**. La primera clasificación descarga los dos modelos. El tiempo que muestra la app corresponde a la inferencia de MobileNetV2 en CPU. La traducción se calcula después.

## Resultados de las pruebas

![La app clasifica al gato y muestra la etiqueta inglesa y su traducción al español](captura-gato.png)

| Etiqueta en inglés | Traducción que mostró la app | ¿Qué salió mal? |
|---|---|---|
| breastplate, aegis, egis | pectoral, escudo, egis | «Pectoral» describe la pieza de armadura. El traductor dejó «egis» en inglés, aunque es otra forma de escribir «aegis». Para identificar la pieza en la imagen basta con «peto». |
| tabby, tabby cat | Tabby, gato Tabby | El modelo tradujo «cat» como «gato», pero dejó «Tabby» como si fuera un nombre propio. La palabra describe el patrón del pelaje. Una etiqueta más clara sería «gato atigrado». |
| lynx, catamount | Lince, catamontaña | La primera palabra está bien traducida. Para la segunda, el modelo produjo «catamontaña», una forma que no identifica claramente al animal en español. Para esta categoría usaría «lince». |

La app le pasa al traductor la etiqueta completa, incluidas las comas. Por eso un mismo resultado puede tener una palabra bien traducida y otra que pierda el sentido.
