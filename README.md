# Automação de Consolidação de Relatórios via Email

## Sobre o Projeto

Este projeto simula a solução de um problema real enfrentado por um gerente geral de uma rede de lojas.

Cada unidade envia periodicamente planilhas por email contendo:

- Relatório de vendas  
- Lista de pedidos de reposição  

O processo manual envolve:

- Baixar anexos manualmente  
- Conferir a estrutura das planilhas  
- Consolidar os dados  
- Gerar relatórios finais organizados  

Essa aplicação automatiza todo o fluxo, reduzindo:

- Trabalho manual  
- Erros operacionais  
- Tempo de consolidação  

---

## Fluxo da Aplicação

O sistema executa as seguintes etapas:

1. Conecta ao servidor de email via IMAP  
2. Filtra mensagens por assunto e remetente autorizado  
3. Faz download automático dos anexos  
4. Valida a estrutura das planilhas:
   - Verificação de colunas esperadas  
   - Rejeição de colunas inesperadas  
   - Verificação de DataFrame vazio  
5. Consolida os dados utilizando pandas  
6. Gera relatório final em Excel com formatação profissional  

---

## Arquitetura do Projeto

```
├── main.py              # Orquestração do fluxo principal
├── src/
├── get_dfs.py           # Extração e transformação dos dados
├── validators.py        # Validação estrutural de DataFrames
├── exceptions.py        # Exceções customizadas
├── report_builder.py    # Construção do relatório final
├── styles.py            # Definição de estilos Excel
├── read_json.py         # Leitura de configurações
└── settings.json        # Configurações locais
```

### Separação de Responsabilidades

- **GetDfs**: Responsável por download e processamento dos arquivos.
- **df_validator**: Valida integridade estrutural dos dados.
- **DataFrameException**: Exceção customizada para falhas de validação.
- **ReportBuilder**: Geração do arquivo Excel consolidado.
- **ExcelStyles**: Padronização visual dos relatórios.

A estrutura foi pensada para manter o código modular, reutilizável e de fácil manutenção.

---

## Tecnologias Utilizadas

- Python 3  
- pandas  
- imap_tools  
- xlsxwriter  
- pathlib  
- json  

---

## Resultado Gerado

Ao final da execução, o sistema gera um arquivo Excel contendo:

- Aba "Total Vendido"  
  - Faturamento por unidade  
  - Linha de total com fórmula dinâmica (SUBTOTAL)  

- Aba "Lista de Compras"  
  - Quantidade total de itens agregados  
  - Formatação padronizada  

O relatório é gerado já formatado para leitura gerencial.

---

## Como Executar

1. Clone o repositório  
2. Crie e ative um ambiente virtual:

```bash
python -m venv venv
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

4. Configure o arquivo `settings.json` com:
   - Diretório base
   - App password do Gmail (Senha para o IMAP)
   - Seu email
   - Emails para as buscas de anexos

5. Execute:

```bash
python main.py
```

---

## Melhorias Futuras

- Implementação de logging estruturado  
- Testes automatizados com pytest  
- Containerização com Docker  

---

## Objetivo do Projeto

Este projeto foi desenvolvido com foco em:

- Prática de automação com Python  
- Manipulação e validação de dados com pandas  
- Aplicação de boas práticas de organização de código  
- Simulação de cenário real de negócio  