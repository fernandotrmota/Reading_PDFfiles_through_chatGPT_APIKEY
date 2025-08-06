import pdfplumber
from openai import OpenAI

with pdfplumber.open(r"INSIRA AQUI O CAMINHO DO SEU PDF") as pdf:
    texto = pdf.pages[0].extract_text()

client = OpenAI(api_key="INSIRA AQUI SUA API_KEY")

response = client.responses.create(
    model="gpt-3.5-turbo",
    instructions="Estou tirando informações de um PDF, usei o pdfplumber pra extrair o texto de um pdf do meu fornecedor.",
    input=f"Quero listar todos os produtos deste PDF {texto}. Quero modelo do produto, quantidade por caixa e o preço unitário de cada. Além disso, quero que você indique informações gerais do PDF, como quantidade de produtos, nome do fornecedor, etc",
)

print(response.output_text)