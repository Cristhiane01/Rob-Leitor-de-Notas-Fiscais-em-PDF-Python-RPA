
import fitz
import pandas as pd
import re
from pathlib import Path

# Caminhos do projeto
PASTA_DOCUMENTOS = Path("documentos")
PASTA_RESULTADOS = Path("resultados")

PASTA_RESULTADOS.mkdir(exist_ok=True)


# 1. Ler o conteúdo do PDF
def ler_pdf(caminho):
    texto = ""

    with fitz.open(caminho) as documento:
        for pagina in documento:
            texto += pagina.get_text()

    return texto


# 2. Extrair informações usando Regex
def extrair_dados(texto):

    cnpj = re.search(
        r"CNPJ\s*:\s*([\d./-]+)",
        texto,
        re.IGNORECASE
    )

    numero = re.search(
        r"(?:Numero|Número)\s+da\s+Nota\s*:\s*(\d+)",
        texto,
        re.IGNORECASE
    )

    valor = re.search(
        r"Valor\s+Total\s*:\s*R\$\s*([\d.]+,\d{2})",
        texto,
        re.IGNORECASE
    )

    return {
        "CNPJ": cnpj.group(1) if cnpj else None,
        "Numero da Nota": numero.group(1) if numero else None,
        "Valor Total": valor.group(1) if valor else None
    }


# 3. Validar informações
def validar_dados(dados):

    problemas = []

    if not dados["CNPJ"]:
        problemas.append("CNPJ ausente")

    elif not re.fullmatch(
        r"\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}",
        dados["CNPJ"]
    ):
        problemas.append("CNPJ com formato invalido")

    if not dados["Numero da Nota"]:
        problemas.append("Numero da nota ausente")

    if not dados["Valor Total"]:
        problemas.append("Valor total ausente")

    if problemas:
        return "PENDENTE: " + "; ".join(problemas)

    return "VALIDADO"


# 4. Processar documentos
def processar_documentos():

    resultados = []

    arquivos = list(PASTA_DOCUMENTOS.glob("*.pdf"))

    if not arquivos:
        print("Nenhum PDF encontrado na pasta documentos.")
        return

    for arquivo in arquivos:

        print(f"Processando: {arquivo.name}")

        try:
            texto = ler_pdf(arquivo)

            dados = extrair_dados(texto)

            status = validar_dados(dados)

            resultados.append({
                "Arquivo": arquivo.name,
                **dados,
                "Status": status
            })

        except Exception as erro:
            resultados.append({
                "Arquivo": arquivo.name,
                "CNPJ": None,
                "Numero da Nota": None,
                "Valor Total": None,
                "Status": f"ERRO: {erro}"
            })

    # 5. Exportar para Excel
    planilha = pd.DataFrame(resultados)

    caminho_excel = PASTA_RESULTADOS / "relatorio_notas.xlsx"

    planilha.to_excel(caminho_excel, index=False)

    print("\nProcessamento finalizado!")
    print(f"Relatorio salvo em: {caminho_excel}")

    print("\nResumo:")
    print(planilha["Status"].value_counts().to_string())


if __name__ == "__main__":
    processar_documentos()
