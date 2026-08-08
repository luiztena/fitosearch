# teste.py
# Conjunto de testes para validação do FitoSearch
# Execute com: python teste.py

import requests

BASE_URL = "http://127.0.0.1:5000"

TESTES = [
    # (termo, espera_resultados, palavras_esperadas_no_primeiro, palavras_nao_esperadas)
    ("ferrugem soja", True, ["ferrugem", "soja"], []),
    ("soja", True, ["soja"], ["anesthesia", "SOJA"]),
    ("oidio", True, ["oídio"], []),
    ("café", False, [], []),  # CrossRef não cobre bem, então pode vir vazio
    ("resistência", True, ["resistência"], []),  # deve passar, mas artigos de fitopatologia
    ("tratamento", True, ["tratamento"], []),
    ("mandioca", True, ["mandioca"], []),
    ("milho", True, ["milho"], []),
    ("controle biológico", True, ["controle biológico"], []),
    ("míldio", True, ["míldio"], []),
]

print("=" * 60)
print("TESTES DO FITOSEARCH")
print("=" * 60)

for termo, espera_resultados, palavras_boas, palavras_ruins in TESTES:
    print(f"\n--- Busca: '{termo}' ---")
    try:
        resp = requests.get(f"{BASE_URL}/buscar", params={"q": termo}, timeout=15)
        dados = resp.json()

        if dados.get("erro"):
            print(f"  ❌ ERRO: {dados['erro']}")
            continue

        total = dados.get("total", 0)
        resultados = dados.get("resultados", [])

        if espera_resultados and total == 0:
            print(f"  ⚠️  Esperava resultados, mas veio vazio.")
        elif not espera_resultados and total > 0:
            print(f"  ⚠️  Não esperava resultados, mas veio {total}.")
        else:
            print(f"  ✅ Total: {total} resultado(s)")

        # Mostra os 3 primeiros títulos
        for i, artigo in enumerate(resultados[:3]):
            titulo = artigo.get("titulo") or "Sem título"
            periodico = artigo.get("periodico") or "Sem periódico"
            print(f"  #{i+1}: {titulo[:100]}...")
            print(f"      Periódico: {periodico}")

            # Verifica palavras boas
            for palavra in palavras_boas:
                if palavra.lower() in titulo.lower():
                    print(f"      ✅ Contém '{palavra}'")

            # Verifica palavras ruins
            for palavra in palavras_ruins:
                if palavra.lower() in titulo.lower():
                    print(f"      ❌ Contém palavra indesejada '{palavra}'")

    except Exception as e:
        print(f"  ❌ Falha na requisição: {e}")

print("\n" + "=" * 60)
print("FIM DOS TESTES")
print("=" * 60)