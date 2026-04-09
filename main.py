import csv
import requests
from bs4 import BeautifulSoup

# Durante o desenvolvimento, o CSV gerado apresentava o símbolo £ corrompido como Â£. Com o auxílio do Claude Code, 
# encontrei que o problema era de encoding: a biblioteca requests inferiu incorretamente o encoding da resposta como latin-1. 


# A solução aplicada foi forçar resposta.encoding = "utf-8" antes de processar o texto....

url = "http://books.toscrape.com/"
resposta = requests.get(url)

resposta.encoding = "utf-8"

if resposta.status_code != 200:
    print(f"Erro ao conectar ao site. Status: {resposta.status_code}")
    exit()

print("Conexão bem-sucedida!")

soup = BeautifulSoup(resposta.text, "html.parser")
print(soup.find("title").text.strip())

livros_html = soup.find_all("article", class_="product_pod")
print(f"Total de livros encontrados: {len(livros_html)}")

dados_extraidos = []

for livro in livros_html:
    titulo = livro.find("h3").find("a")["title"]
    preco = livro.find("p", class_="price_color").text.strip()

    dados_extraidos.append({"titulo": titulo, "preco": preco})

print(dados_extraidos)

with open("relatorio_livros.csv", "w", newline="", encoding="utf-8") as arquivo:
    escritor = csv.DictWriter(arquivo, fieldnames=["titulo", "preco"])
    escritor.writeheader()
    escritor.writerows(dados_extraidos)

print("Relatório CSV gerado com sucesso!")
