import argparse
import torch
from diffusers import StableDiffusionPipeline
from pathlib import Path
from datetime import datetime
import sys

# --- Configuración ---
OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)
# Usamos un modelo base de Stable Diffusion. Es más pequeño y rápido en CPU que SDXL.
MODEL_ID = "runwayml/stable-diffusion-v1-5"

# --- Funciones ---
def generate_safe_filename(prompt: str) -> str:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_prompt = "".join(c if c.isalnum() else "_" for c in prompt.lower().strip())
    return f"{timestamp}_{safe_prompt[:50]}.png"

def main():
    parser = argparse.ArgumentParser(description="Genera una imagen localmente usando CPU.")
    parser.add_argument("prompt", type=str, help="La descripción de la imagen a generar.")
    args = parser.parse_args()

    # Añadimos modificadores al prompt para guiar al modelo hacia el estilo pixel art
    final_prompt = f"{args.prompt}, pixel art, 8-bit, retro, nes, pixelated"

    print("--- Generador de Imágenes Local (CPU) ---")
    print(f"Modelo a usar: {MODEL_ID}")
    print("\nADVERTENCIA: La primera vez que se ejecuta, se descargarán varios GB de datos del modelo.")
    print("Esto solo sucede una vez.")

    try:
        print("\nCargando el modelo en memoria (puede tardar)...")
        # Cargamos el pipeline y lo forzamos a usar el tipo de dato estándar para CPU
        pipe = StableDiffusionPipeline.from_pretrained(MODEL_ID, torch_dtype=torch.float32)
        # Forzamos la ejecución en CPU
        pipe = pipe.to("cpu")
    except Exception as e:
        print(f"Error al cargar el modelo: {e}", file=sys.stderr)
        print("Asegúrate de tener conexión a internet la primera vez que lo ejecutas.", file=sys.stderr)
        sys.exit(1)

    print("\n¡Modelo cargado! Iniciando la generación de la imagen.")
    print("ADVERTENCIA: Este proceso será MUY LENTO (varios minutos a más de una hora).")
    print("El programa parecerá congelado, pero está trabajando. Por favor, ten paciencia.")

    try:
        # Generamos la imagen
        image = pipe(final_prompt).images[0]
    except Exception as e:
        print(f"Error durante la generación de la imagen: {e}", file=sys.stderr)
        sys.exit(1)

    filename = generate_safe_filename(args.prompt)
    save_path = OUTPUT_DIR / filename
    
    print(f"\n✅ ¡Imagen generada! Guardando en {save_path}...")
    image.save(save_path)
    print("🎉 ¡Éxito! Proceso completado.")

if __name__ == "__main__":
    main()
