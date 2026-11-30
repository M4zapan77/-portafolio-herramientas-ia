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

## Comprobación de las traducciones

El traductor recibe únicamente la etiqueta. Para revisar cómo maneja palabras ambiguas, se pueden probar estos tres términos desde la misma carpeta con el entorno virtual activo. Si la app sigue abierta en esa terminal, detenla con Ctrl+C.

```bash
python -c "from app import traducir; print([(e, traducir(e)) for e in ['tiger cat', 'walking stick', 'jaguar']])"
```

| Etiqueta de prueba | Qué revisar en la salida |
|---|---|
| tiger cat | En una foto de un gato doméstico, «gato atigrado» describe el pelaje. Una traducción que identifique al animal como un tigre cambia su significado. |
| walking stick | En la categoría de insectos, el término se refiere al insecto palo. «Bastón» sería una traducción válida en una conversación sobre caminatas, pero incorrecta para esa foto. |
| jaguar | En una foto del felino, «jaguar» ya es una traducción correcta. Sirve de control: conservar la palabra inglesa no implica por sí solo un error. |

**Evidencia pendiente.** Estos son casos de prueba. Falta registrar tres errores observados con su salida literal y adjuntar una captura de la app donde se vean las dos etiquetas.

