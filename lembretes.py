import json
import os

ARQ = "dados_lembretes.json"


def salvar_lembrete(texto):

    dados = []

    if os.path.exists(ARQ):

        try:
            with open(ARQ, "r", encoding="utf-8") as arquivo:
                conteudo = arquivo.read().strip()

                if conteudo:
                    dados = json.loads(conteudo)

        except Exception:
            dados = []

    dados.append(texto)

    with open(ARQ, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=4)


def listar_lembretes():

    if not os.path.exists(ARQ):
        return []

    try:
        with open(ARQ, "r", encoding="utf-8") as arquivo:
            conteudo = arquivo.read().strip()

            if not conteudo:
                return []

            return json.loads(conteudo)

    except Exception:
        return []