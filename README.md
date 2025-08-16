# Generador de Pixel Art por CLI

Esta es una herramienta de línea de comandos para generar imágenes de pixel art utilizando la API de Replicate.

## 1. Configuración

### a. Obtener una API Key de Replicate

1.  Visita [Replicate](https://replicate.com/signin).
2.  Inicia sesión con tu cuenta de GitHub.
3.  Ve a tu [Dashboard](https://replicate.com/dashboard) y copia tu token de API. Es una cadena de texto que empieza con `r8_...`.

### b. Configurar el Entorno

1.  **Crea el archivo `.env`**: En la raíz del proyecto, crea un archivo llamado `.env`.
2.  **Añade tu API Key**: Dentro del archivo `.env`, añade la siguiente línea, reemplazando `<TU_API_KEY>` con tu token de Replicate:
    ```
    REPLICATE_API_TOKEN=<TU_API_KEY>
    ```

### c. Instalar Dependencias

Asegúrate de tener Python 3 instalado. Luego, instala las librerías necesarias ejecutando:

```bash
pip install -r requirements.txt
```

## 2. Uso

Para generar una imagen, usa el comando `generate`. El programa tomará tu descripción, generará la imagen y la guardará en la carpeta `output/`.

### Sintaxis

```bash
python main.py generate "TU DESCRIPCIÓN AQUÍ"
```

### Ejemplo

```bash
python main.py generate "Un castillo flotando en las nubes, estilo retro RPG"
```

Tras unos segundos, verás un mensaje de éxito y la imagen aparecerá en la carpeta `output/`.

## 3. Ejecutar Tests

Para verificar que todo funciona como se espera, puedes ejecutar los tests automatizados:

```bash
pytest
```
