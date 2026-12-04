
import fitz
from pathlib import Path

# Pasta onde os documentos de teste serão salvos
PASTA = Path("documentos")
PASTA.mkdir(exist_ok=True)

notas = [
    {
        "arquivo": "nota_001.pdf",
        "conteudo": """
        NOTA FISCAL - DOCUMENTO FICTICIO

        CNPJ: 12.345.678/0001-90
        Numero da Nota: 1001
        Valor Total: R$ 1.250,90
        """
    },
    {
        "arquivo": "nota_002.pdf",
        "conteudo": """
        NOTA FISCAL - DOCUMENTO FICTICIO

        CNPJ: 45.678.901/0001-23
        Numero da Nota: 1002
        Valor Total: R$ 850,00
        """
    },
    {
        "arquivo": "nota_003.pdf",
        "conteudo": """
        NOTA FISCAL - DOCUMENTO FICTICIO

        CNPJ: 98.765.432/0001-10
        Numero da Nota: 1003
        """
    }
]

for nota in notas:
    documento = fitz.open()
    pagina = documento.new_page()

    pagina.insert_text(
        (50, 70),
        nota["conteudo"],
        fontsize=12
    )

    caminho = PASTA / nota["arquivo"]
    documento.save(caminho)
    documento.close()

    print(f"Documento criado: {caminho}")

print("\nNotas fiscais ficticias geradas com sucesso!")
