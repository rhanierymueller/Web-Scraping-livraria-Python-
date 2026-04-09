# Projeto de Web Scraping - Livraria Books to Scrape

Projeto de web scraping desenvolvido em Python que coleta dados de livros do site [books.toscrape.com](http://books.toscrape.com/) e exporta as informações para um arquivo CSV.

## O que o projeto faz

- Acessa o site books.toscrape.com
- Extrai o título e o preço de cada livro listado na página
- Salva os dados em um arquivo `relatorio_livros.csv`

## Como rodar

```bash
pip install requests beautifulsoup4
python3 main.py
```

## Uso de IA

- Claude Code (Anthropic) — auxiliou na depuração do problema de encoding do símbolo £ no CSV gerado
