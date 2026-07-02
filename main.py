from assistente import interpretar
from voz import falar
from ocr import ler_imagem
from pdf_reader import ler_pdf
from lembretes import salvar_lembrete
from datetime import datetime

print("===================================")
print(" ASSISTENTE ASSISTIVO INTELIGENTE ")
print("===================================")

while True:

    comando = input("\nVocê: ").strip()

    acao = interpretar(comando)

    resposta = ""

    # ---------------- HORA ----------------
    if acao == "hora":
        agora = datetime.now().strftime("%H:%M")
        resposta = f"Agora são {agora}"

    # ---------------- LEMBRETE ----------------
    elif acao == "lembrete":
        texto = input("Digite o lembrete: ").strip()

        salvar_lembrete(texto)
        resposta = "Lembrete salvo com sucesso."

    # ---------------- OCR ----------------
    elif acao == "ocr":
        caminho = input("Caminho da imagem: ").strip()
        resposta = ler_imagem(caminho)

    # ---------------- PDF ----------------
    elif acao == "pdf":
        caminho = input("Caminho do PDF: ").strip()
        resposta = ler_pdf(caminho)

    # ---------------- SAIR ----------------
    elif acao == "sair":
        resposta = "Até logo!"
        print("\nAssistente:", resposta)
        falar(resposta)
        break

    # ---------------- PADRÃO ----------------
    else:
        resposta = "Não entendi o comando."

    # 🔥 REGRA ÚNICA (EVITA DUPLICAÇÃO)
    if resposta:
        resposta = str(resposta).strip()
        
        print(f"\nAssistente: {resposta}")
        falar(resposta)