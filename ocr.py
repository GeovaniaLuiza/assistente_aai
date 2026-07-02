import pytesseract
from PIL import Image, ImageEnhance, ImageOps

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def ler_imagem(caminho):

    try:
        img = Image.open(caminho)

        # 🔥 pré-processamento essencial (sem exagero)
        img = img.convert("L")  # grayscale simples
        img = ImageOps.autocontrast(img)

        img = img.resize((img.width * 2, img.height * 2))

        img = ImageEnhance.Contrast(img).enhance(2)

        # 🔥 config única mais estável
        config = r"--oem 3 --psm 6"

        texto = pytesseract.image_to_string(img, config=config)

        texto = texto.strip()

        if len(texto.split()) < 3:
            return "Não foi possível reconhecer texto na imagem."

        return texto

    except Exception as e:
        return f"Erro ao processar imagem: {str(e)}"