🤖 Robô Leitor de Notas Fiscais em PDF | Python RPA
📌 Sobre o projeto
Este projeto consiste no desenvolvimento de um robô de automação (RPA) utilizando Python, com o objetivo de automatizar a leitura e extração de informações de notas fiscais em formato PDF.
A solução simula um processo empresarial no qual diversos documentos precisam ser analisados manualmente para coletar informações importantes, como CNPJ, número da nota fiscal e valor total.
O robô realiza essa atividade automaticamente, identifica informações ausentes ou inválidas e organiza os resultados em uma planilha Excel.
O projeto utiliza documentos fictícios exclusivamente para fins de estudo e demonstração técnica.
🎯 Objetivo
Desenvolver uma solução de automação capaz de:
Ler automaticamente arquivos PDF de uma pasta.
Extrair informações relevantes dos documentos.
Identificar campos ausentes ou com formato inválido.
Validar os dados extraídos.
Organizar as informações em uma estrutura tabular.
Gerar automaticamente um relatório em Excel.
💡 Problema identificado
Em processos administrativos e financeiros, a conferência manual de notas fiscais pode consumir tempo e aumentar o risco de erros operacionais.
A análise individual de cada documento dificulta a padronização das informações e pode ocasionar falhas na identificação de dados ausentes.
⚙️ Solução desenvolvida
Foi desenvolvido um robô em Python para automatizar as etapas de leitura, extração, validação e consolidação das informações.
O processo funciona da seguinte maneira:
O robô localiza os arquivos PDF disponíveis na pasta de documentos.
Realiza a leitura do conteúdo de cada arquivo.
Utiliza expressões regulares (Regex) para localizar CNPJ, número da nota e valor total.
Executa validações para identificar informações ausentes ou com formato incorreto.
Classifica os documentos conforme o resultado da validação.
Exporta os dados processados para uma planilha Excel.
🔄 Fluxo de funcionamento
INÍCIO
   |
   v
Localizar arquivos PDF
   |
   v
Ler conteúdo dos documentos
   |
   v
Extrair informações com Regex
   |
   v
Validar os dados
   |
   v
Existem informações ausentes?
   |
   |------ SIM ------> Classificar como PENDENTE
   |
   |------ NÃO ------> Classificar como VALIDADO
   |
   v
Consolidar informações
   |
   v
Gerar relatório Excel
   |
   v
FIM
🛠️ Tecnologias utilizadas
Tecnologia	Aplicação
Python	Linguagem principal do projeto
PyMuPDF	Leitura e extração de texto de arquivos PDF
Regex (re)	Identificação e extração de informações
Pandas	Organização e manipulação dos dados
OpenPyXL	Suporte à geração de arquivos Excel
📂 Estrutura do projeto
robo-leitor-pdf/
│
├── documentos/
│   └── Notas fiscais fictícias em PDF
│
├── resultados/
│   └── relatorio_notas.xlsx
│
├── main.py
├── gerar_notas_teste.py
├── requirements.txt
└── README.md
📊 Resultado esperado
Após executar o robô, é gerado automaticamente um relatório Excel contendo:
Campo	Descrição
Arquivo	Nome do documento processado
CNPJ	CNPJ extraído do PDF
Número da Nota	Identificação da nota fiscal
Valor Total	Valor identificado no documento
Status	Resultado da validação
Os documentos são classificados em:
VALIDADO: quando todos os campos obrigatórios estão presentes e o CNPJ possui o formato esperado.
PENDENTE: quando existem informações ausentes ou inconsistentes.
ERRO: quando ocorre uma falha durante o processamento do documento.
▶️ Como executar o projeto
1. Clonar o repositório
git clone URL_DO_SEU_REPOSITORIO
2. Acessar a pasta
cd robo-leitor-pdf
3. Instalar as dependências
python -m pip install -r requirements.txt
4. Gerar os documentos fictícios
python gerar_notas_teste.py
5. Executar o robô
python main.py
6. Consultar o resultado
Após a execução, o relatório estará disponível em:
resultados/relatorio_notas.xlsx
📈 Benefícios da automação
Redução de atividades manuais.
Padronização da extração de informações.
Identificação de inconsistências.
Maior agilidade no processamento documental.
Organização centralizada dos dados.
Facilidade para identificar documentos que precisam de análise.
🚀 Melhorias futuras
Implementar OCR para leitura de PDFs digitalizados como imagens.
Criar uma interface gráfica para execução do robô.
Desenvolver um dashboard com indicadores de processamento.
Implementar registro de logs das execuções.
Adicionar validação matemática dos dígitos verificadores do CNPJ.
Permitir o processamento de diferentes modelos de notas fiscais.
👩‍💻 Desenvolvimento
Projeto desenvolvido para fins de aprendizado e construção de portfólio na área de Tecnologia, RPA e Automação de Processos.
Competências desenvolvidas: Python, lógica de programação, automação de processos, extração de dados, validação de informações e manipulação de arquivos.
⭐ Se este projeto foi útil, fique à vontade para explorar o repositório!
Status: Em desenvolvimento.
