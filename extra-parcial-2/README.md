# Diez componentes de Gradio

[Ver la infografía de una página (PDF)](infografia-gradio.pdf)

Los primeros cinco componentes reciben datos. Los otros cinco muestran lo que devuelve una función. La columna «Entrada o salida» indica el uso elegido en cada ejemplo.

| # | Componente | Entrada o salida | Para qué sirve | En qué proyecto de IA lo usarías | Ejemplo de código |
|---|---|---|---|---|---|
| 1 | `gr.Slider` | Entrada | Ajusta un valor dentro de un intervalo. | Cambiar cuántas predicciones muestra un clasificador. | `gr.Slider(1, 10, value=3, step=1)` |
| 2 | `gr.Radio` | Entrada | Permite elegir una sola opción visible. | Elegir el idioma de salida de un traductor. | `gr.Radio(["ES", "EN"], value="ES")` |
| 3 | `gr.Checkbox` | Entrada | Activa o desactiva una opción. | Decidir si un transcriptor incluye marcas de tiempo. | `gr.Checkbox(label="Incluir tiempos")` |
| 4 | `gr.Dropdown` | Entrada | Abre una lista para elegir un elemento. | Seleccionar qué modelo analiza una imagen. | `gr.Dropdown(["MobileNet", "ResNet"])` |
| 5 | `gr.Number` | Entrada | Recibe un número escrito por el usuario. | Fijar una semilla para repetir una generación de imágenes. | `gr.Number(value=42, precision=0)` |
| 6 | `gr.Dataframe` | Salida | Organiza resultados en filas y columnas. | Comparar la precisión de varios clasificadores. | `gr.Dataframe(headers=["Modelo", "Acierto"])` |
| 7 | `gr.JSON` | Salida | Muestra datos con claves y valores. | Inspeccionar la respuesta de una API de clasificación. | `gr.JSON(value={"clase": "gato"})` |
| 8 | `gr.Markdown` | Salida | Presenta texto con formato y encabezados. | Mostrar el resumen que generó un modelo de lenguaje. | `gr.Markdown("**Resumen** del texto")` |
| 9 | `gr.HighlightedText` | Salida | Resalta fragmentos según su categoría. | Marcar los lugares detectados por un modelo de entidades. | `gr.HighlightedText(value=[("León", "Lugar")])` |
| 10 | `gr.Code` | Salida | Presenta código con resaltado de sintaxis. | Revisar un fragmento generado por un asistente de Python. | `gr.Code(value="print(42)", language="python")` |

Para probar una línea, importa Gradio con `import gradio as gr` y crea el componente dentro de `with gr.Blocks() as app:`. Después del bloque, llama a `app.launch()`.

[Documentación de los componentes de Gradio](https://www.gradio.app/docs/gradio)

