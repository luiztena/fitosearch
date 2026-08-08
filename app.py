import difflib
import unicodedata
import re
import requests
from flask import Flask, request, jsonify, render_template
from dominio import PALAVRAS_DOMINIO

app = Flask(__name__)

CROSSREF_URL = "https://api.crossref.org/works"
TIMEOUT = 10  # segundos
HEADERS = {
    "User-Agent": "FitoSearch/1.0 (mailto:seu-email@exemplo.com)"
}

# ============================================================
# Lista curada de culturas agrícolas
# ============================================================
CULTURAS = [
    "soja", "milho", "café", "cafe", "cacau", "mandioca", "feijão", "feijao",
    "arroz", "algodão", "algodao", "cana", "cana-de-açúcar", "trigo",
    "tomate", "batata", "banana", "citros", "laranja", "uva", "eucalipto",
    "seringueira", "dendê", "dende", "açaí", "acai", "pimenta-do-reino",
    "mamão", "mamao", "cebola", "alho", "cenoura", "beterraba", "alface",
    "repolho", "couve", "brócolis", "brocolis", "pimentão", "pimentao",
    "berinjela", "abóbora", "abobora", "pepino", "melancia", "melão",
    "melao", "maracujá", "maracuja", "abacaxi", "coco", "manga",
    "sorgo", "girassol", "amendoim", "gergelim",
]

# ============================================================
# Vocabulário de contexto de doença (usado apenas no score)
# ============================================================
PALAVRAS_DOENCA = [
    "patógeno", "patógenos", "pathogen", "pathogens",
    "infecção", "infection", "infecções", "infections",
    "inóculo", "inoculum",
    "patogênese", "pathogenesis",
    "patogenicidade", "pathogenicity",
    "sintomatologia", "symptomatology",
    "etiologia", "etiology",
    "virulência", "virulence",
    "fungicida", "fungicide", "fungicidas", "fungicides",
    "epidemiologia", "epidemiology",
    "epifitia", "epiphytotic",
    "doença", "disease", "doenças", "diseases",
    "controle químico", "chemical control",
    "controle biológico", "biological control",
    "resistência varietal", "varietal resistance",
    "manejo integrado", "integrated management",
]

# ============================================================
# Lista branca de periódicos de fitopatologia
# ============================================================
PERIODICOS_FITOPATOLOGIA = [
    "plant disease",
    "phytopathology",
    "tropical plant pathology",
    "fitopatologia brasileira",
    "summa phytopathologica",
    "european journal of plant pathology",
    "plant pathology",
    "physiological and molecular plant pathology",
    "canadian journal of plant pathology",
    "australasian plant pathology",
    "journal of phytopathology",
    "plant health progress",
    "crop protection",
    "pest management science",
    "biological control",
    "agropecuária catarinense",
    "scientia agraria",
    "agrarian",
    "ciência rural",
    "pesquisa agropecuária brasileira",
    "revista brasileira de milho e sorgo",
    "revista verde de agroecologia e desenvolvimento sustentável",
    "summa phytopathologica",
    "arquivos de ciências veterinárias e zoologia da unipar",
    "revista em agronegócio e meio ambiente",
    "bioscience journal",
    "revista árvore",
    "ciencia y tecnología",
    "ra ximhai",
    "ornamental horticulture",
    "horticultura brasileira",
    "irriga",
    "journal of oilseeds research",
    "plant archives",
    "outlook on agriculture",
    "plant health instructor",
    "revista de geopolítica",
    "revista educar mais",
    "revista de engenharia e pesquisa aplicada",
    "revista uningá",
    "solo journal of anesthesi, pain and critical care",  # <-- NÃO é fitopatologia!
]

# ============================================================
# Vocabulário para correção ortográfica
# ============================================================
VOCABULARIO_CONHECIDO = list(set(
    [c.lower() for c in CULTURAS] + [p.lower() for p in PALAVRAS_DOMINIO]
))

TAMANHO_MINIMO_PARA_CORRECAO = 4


# ============================================================
# Funções utilitárias
# ============================================================

def remover_acentos(texto):
    """Remove diacríticos para comparação, preservando o texto original."""
    nfkd = unicodedata.normalize("NFKD", texto)
    return "".join(c for c in nfkd if not unicodedata.combining(c))


# Mapas para correção ortográfica com preservação de acentos
MAPA_SEM_ACENTO = {remover_acentos(v): v for v in VOCABULARIO_CONHECIDO}
VOCABULARIO_SEM_ACENTO = list(MAPA_SEM_ACENTO.keys())


# ============================================================
# Separação entre termos unitários e compostos
# ============================================================

def eh_composto(termo):
    """Verifica se o termo contém espaços ou hífens (frase composta)."""
    return " " in termo or "-" in termo


TERMOS_UNITARIOS = [p for p in PALAVRAS_DOMINIO if not eh_composto(p)]
TERMOS_COMPOSTOS = [p for p in PALAVRAS_DOMINIO if eh_composto(p)]


def gerar_radical(palavra, tamanho=5):
    """Trunca a palavra (sem acento) para um radical de tamanho fixo."""
    sem_acento = remover_acentos(palavra.lower())
    return sem_acento[:tamanho] if len(sem_acento) >= tamanho else sem_acento


RADICAIS_DOMINIO = list(set(
    gerar_radical(p, tamanho=5) for p in TERMOS_UNITARIOS if len(p) >= 4
))

FRASES_DOMINIO = [remover_acentos(p.lower()) for p in TERMOS_COMPOSTOS]


def tokenizar(texto):
    """Extrai palavras inteiras do texto, sem acento, minúsculas."""
    return [remover_acentos(t.lower()) for t in re.findall(r"\w+", texto, re.UNICODE)]


def extrair_ano(item):
    """Extrai o ano de publicação (impresso ou online)."""
    date_parts = None
    if "published-print" in item and "date-parts" in item["published-print"]:
        date_parts = item["published-print"]["date-parts"]
    elif "published-online" in item and "date-parts" in item["published-online"]:
        date_parts = item["published-online"]["date-parts"]
    if date_parts and date_parts[0]:
        return str(date_parts[0][0])
    return None


def extrair_autores(item):
    """Formata lista de autores como 'Sobrenome, Nome' separados por '; '."""
    autores = item.get("author", [])
    nomes = []
    for autor in autores:
        family = autor.get("family", "")
        given = autor.get("given", "")
        nome_completo = f"{family}, {given}" if family and given else family or given
        if nome_completo:
            nomes.append(nome_completo)
    return "; ".join(nomes) if nomes else None


def normalizar(item):
    """Extrai e normaliza os campos desejados de um item do CrossRef."""
    titulo_lista = item.get("title", [])
    titulo = titulo_lista[0] if titulo_lista else None

    autores = extrair_autores(item)
    ano = extrair_ano(item)
    periodico_lista = item.get("container-title", [])
    periodico = periodico_lista[0] if periodico_lista else None
    doi = item.get("DOI")
    link = f"https://doi.org/{doi}" if doi else None
    resumo = item.get("abstract")

    return {
        "titulo": titulo,
        "autores": autores,
        "ano": ano,
        "periodico": periodico,
        "link": link,
        "resumo": resumo
    }


def eh_relacionado_ao_dominio(item):
    titulo = (item.get("title") or [""])[0] if item.get("title") else ""
    resumo = item.get("abstract") or ""
    texto = f"{titulo} {resumo}"
    texto_normalizado = remover_acentos(texto.lower())

    # Debug de frases compostas
    frases_casadas = [f for f in FRASES_DOMINIO if f in texto_normalizado]
    if frases_casadas:
        print(f"[DEBUG DOMÍNIO] Frases casadas em '{titulo[:80]}...': {frases_casadas}")

    # Debug de tokens
    tokens = tokenizar(texto)
    tokens_casados = []
    for token in tokens:
        if len(token) >= 4 and token[:5] in RADICAIS_DOMINIO:
            tokens_casados.append((token, token[:5]))

    if frases_casadas or tokens_casados:
        if tokens_casados:
            print(f"[DEBUG DOMÍNIO] Tokens casados em '{titulo[:80]}...': {tokens_casados}")
        return True
    return False
    """
    Verifica se título ou resumo contém palavras do domínio.
    - Para termos compostos: exige a frase inteira normalizada.
    - Para termos unitários: usa match por radical/prefixo.
    """
    titulo = (item.get("title") or [""])[0] if item.get("title") else ""
    resumo = item.get("abstract") or ""
    texto = f"{titulo} {resumo}"
    texto_normalizado = remover_acentos(texto.lower())

    # 1. Verifica frases compostas (match exato da frase normalizada)
    if any(frase in texto_normalizado for frase in FRASES_DOMINIO):
        return True

    # 2. Verifica termos unitários por radical/prefixo
    tokens = tokenizar(texto)
    for token in tokens:
        if len(token) >= 4 and token[:5] in RADICAIS_DOMINIO:
            return True

    return False


def corrigir_termo(termo):
    """
    Corrige erros de digitação comparando cada palavra contra o vocabulário conhecido.
    Normaliza acentos antes da comparação para evitar falsas distâncias.
    """
    palavras = termo.split()
    palavras_corrigidas = []
    for palavra in palavras:
        if len(palavra) < TAMANHO_MINIMO_PARA_CORRECAO:
            palavras_corrigidas.append(palavra)
            continue
        palavra_normalizada = remover_acentos(palavra.lower())
        correspondencias = difflib.get_close_matches(
            palavra_normalizada, VOCABULARIO_SEM_ACENTO, n=1, cutoff=0.82
        )
        if correspondencias:
            palavras_corrigidas.append(MAPA_SEM_ACENTO[correspondencias[0]])
        else:
            palavras_corrigidas.append(palavra)
    return " ".join(palavras_corrigidas)


def calcular_score(item, termos_chave):
    """
    Calcula relevância de um item combinando:
    - Pesos por campo: título (5), subject (4), resumo (2)
    - Bônus por termo completo no título (3)
    - Bônus por periódico de fitopatologia (5)
    - Bônus por vocabulário de doença (4)
    - Densidade de domínio (3)
    """
    titulo_lista = item.get("title", [])
    titulo = (titulo_lista[0] if titulo_lista else "") or ""
    resumo = item.get("abstract") or ""
    subject_lista = item.get("subject") or []
    subject_texto = " ".join(subject_lista).lower()
    periodico_lista = item.get("container-title", [])
    periodico = (periodico_lista[0] if periodico_lista else "") or ""

    titulo_lower = titulo.lower()
    resumo_lower = resumo.lower()
    periodico_normalizado = remover_acentos(periodico.lower())

    score = 0.0

    # Pesos por campo
    for termo in termos_chave:
        if termo in titulo_lower:
            score += 5
        if termo in resumo_lower:
            score += 2
        if termo in subject_texto:
            score += 4

    # Bônus por match exato do termo completo no título
    termo_completo = " ".join(termos_chave)
    if termo_completo in titulo_lower:
        score += 3

    # Bônus por periódico de fitopatologia
    if any(periodico_normalizado == remover_acentos(p.lower()) for p in PERIODICOS_FITOPATOLOGIA):
        score += 5

    # Bônus por vocabulário de doença
    texto_completo = f"{titulo} {resumo}"
    texto_normalizado = remover_acentos(texto_completo.lower())
    if any(palavra in texto_normalizado for palavra in PALAVRAS_DOENCA):
        score += 4

    # Densidade de domínio
    tokens = tokenizar(texto_completo)
    if tokens:
        ocorrencias_frases = sum(1 for frase in FRASES_DOMINIO if frase in texto_normalizado)
        ocorrencias_radicais = sum(
            1 for t in tokens if len(t) >= 4 and t[:5] in RADICAIS_DOMINIO
        )
        ocorrencias_dominio = ocorrencias_frases + ocorrencias_radicais
        densidade = ocorrencias_dominio / len(tokens)
        score += densidade * 3

    return score


# ============================================================
# Rotas da aplicação
# ============================================================

@app.route("/buscar")
def buscar():
    """
    Rota de busca.
    Parâmetro: q (string de consulta)
    Retorna JSON com lista de resultados normalizados, filtrados por domínio
    e ordenados por relevância.
    """
    termo = request.args.get("q", "").strip()
    if not termo:
        return jsonify({"erro": "Termo de busca vazio."}), 400

    termo_busca = corrigir_termo(termo)

    print(f"[DEBUG] Termo original: '{termo}'")
    print(f"[DEBUG] Termo corrigido: '{termo_busca}'")

    params = {
        "query": termo_busca,
        "rows": 40,
        "filter": "type:journal-article",
        "mailto": "seu-email@exemplo.com"
    }

    try:
        resposta = requests.get(
            CROSSREF_URL,
            params=params,
            headers=HEADERS,
            timeout=TIMEOUT
        )
        resposta.raise_for_status()
        dados = resposta.json()
        items = dados.get("message", {}).get("items", [])
        print(f"[DEBUG] Itens retornados pelo CrossRef: {len(items)}")

        items_filtrados = [item for item in items if eh_relacionado_ao_dominio(item)]
        print(f"[DEBUG] Itens após filtro de domínio: {len(items_filtrados)}")

        termos_chave = termo_busca.lower().split()
        items_com_score = [(item, calcular_score(item, termos_chave)) for item in items_filtrados]
        items_ordenados = sorted(items_com_score, key=lambda par: par[1], reverse=True)
        print(f"[DEBUG] Itens após score/ordenação: {len(items_ordenados)}")

        for i, (item, score) in enumerate(items_ordenados[:3]):
            titulo = (item.get("title") or [""])[0]
            periodico = (item.get("container-title") or [""])[0]
            print(f"[DEBUG]   #{i+1} (score={score:.2f}): {titulo} [{periodico}]")

        resultados = [normalizar(item) for item, _ in items_ordenados]

        if not resultados:
            return jsonify({
                "resultados": [],
                "total": 0,
                "mensagem": "Nenhum resultado encontrado."
            })

        return jsonify({
            "resultados": resultados,
            "total": len(resultados),
            "mensagem": "ok"
        })

    except requests.exceptions.Timeout:
        return jsonify({"erro": "Tempo limite excedido ao consultar a API."}), 504
    except requests.exceptions.ConnectionError:
        return jsonify({"erro": "Erro de conexão com o serviço de busca."}), 502
    except requests.exceptions.RequestException as e:
        return jsonify({"erro": f"Erro ao comunicar com a API: {str(e)}"}), 502
    except Exception as e:
        return jsonify({"erro": f"Erro interno no servidor: {str(e)}"}), 500


@app.route("/")
def index():
    """Serve o frontend."""
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)