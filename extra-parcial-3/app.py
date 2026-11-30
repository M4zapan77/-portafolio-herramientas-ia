from functools import lru_cache
from pathlib import Path
from time import perf_counter

import gradio as gr
import torch
from transformers import (
    AutoImageProcessor, AutoModelForImageClassification,
    AutoModelForSeq2SeqLM, AutoTokenizer,
)

VISION = "google/mobilenet_v2_1.0_224"
TRADUCCION = "Helsinki-NLP/opus-mt-en-es"


@lru_cache(maxsize=1)
def cargar_traductor():
    tokenizador = AutoTokenizer.from_pretrained(TRADUCCION, use_fast=False)
    traductor = AutoModelForSeq2SeqLM.from_pretrained(TRADUCCION).eval()
    return tokenizador, traductor


@lru_cache(maxsize=1)
def cargar_clasificador():
    procesador = AutoImageProcessor.from_pretrained(VISION, backend="pil")
    modelo = AutoModelForImageClassification.from_pretrained(VISION).eval()
    return procesador, modelo


@torch.inference_mode()
def traducir(etiqueta):
    tokenizador, traductor = cargar_traductor()
    entrada = tokenizador(etiqueta, return_tensors="pt")
    salida = traductor.generate(**entrada, max_new_tokens=96, num_beams=4, do_sample=False)
    return tokenizador.decode(salida[0], skip_special_tokens=True)


@torch.inference_mode()
def clasificar(imagen):
    if imagen is None:
        raise gr.Error("Sube una imagen antes de clasificarla.")
    procesador, modelo = cargar_clasificador()
    entrada = procesador(images=imagen, return_tensors="pt")
    inicio = perf_counter()
    logits = modelo(**entrada).logits
    segundos = perf_counter() - inicio
    valores, indices = logits[0].softmax(dim=0).topk(3)
    etiquetas = [modelo.config.id2label[i] for i in indices.tolist()]
    predicciones = dict(zip(etiquetas, valores.tolist()))
    ingles = etiquetas[0]
    return predicciones, ingles, traducir(ingles), f"{segundos:.3f} s"


def crear_app():
    carpeta = Path(__file__).resolve().parent.parent / "practica-7" / "ejemplos"
    ejemplos = [[str(p)] for p in sorted(carpeta.glob("*"))
                if p.is_file() and p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}]
    return gr.Interface(
        fn=clasificar,
        inputs=gr.Image(type="pil", image_mode="RGB", label="Foto de un objeto"),
        outputs=[
            gr.Label(num_top_classes=3, label="Tres predicciones"),
            gr.Textbox(label="Etiqueta más probable en inglés", interactive=False),
            gr.Textbox(label="Traducción al español", interactive=False),
            gr.Textbox(label="Tiempo del clasificador en CPU", interactive=False),
        ],
        title="¿Qué hay en la foto?",
        description="MobileNetV2 reconoce el objeto y OPUS-MT traduce su primera predicción.",
        examples=ejemplos or None,
        cache_examples=False,
    )


if __name__ == "__main__":
    crear_app().launch()

