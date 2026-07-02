def interpretar(texto):

    texto = texto.lower()

    if "hora" in texto:
        return "hora"

    if "lembrete" in texto:
        return "lembrete"

    if "imagem" in texto:
        return "ocr"

    if "pdf" in texto:
        return "pdf"

    if "sair" in texto:
        return "sair"

    return "desconhecido"