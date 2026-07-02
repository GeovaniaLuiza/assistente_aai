import pdfplumber
import os

def ler_pdf(caminho):

    if not os.path.exists(caminho):
        return "Arquivo PDF não encontrado."

    texto_total = ""

    try:
        with pdfplumber.open(caminho) as pdf:
            for pagina in pdf.pages:

                texto = pagina.extract_text()

                if texto:
                    texto_total += texto + "\n"

        texto_total = texto_total.strip()

        # 🔴 IMPORTANTE: nunca retornar texto falso
        if not texto_total:
            return "PDF não possui texto extraível (provavelmente é imagem/escaneado)."

        return texto_total

    except Exception as e:
        return f"Erro ao ler PDF: {str(e)}"