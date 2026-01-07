# 📊 Data Quality & Observability in a Lakehouse

Este projeto demonstra a implementação de **qualidade de dados e observabilidade básica** em um ambiente de **Lakehouse**, simulando um pipeline real utilizado em contextos de produção.

O foco principal é garantir que **apenas dados confiáveis** avancem entre camadas, além de fornecer **visibilidade operacional** sobre o pipeline.

---

## 🛠️ Tecnologias Utilizadas

- **Python**
- **PySpark**
- **Delta Lake**
- **Great Expectations**
- **Docker**

---

## 📌 O que este projeto faz

1. **Geração de Dados (Camada Bronze)**
   - Simula dados de pedidos de e-commerce.
   - Inclui dados propositalmente inconsistentes para testar qualidade.

2. **Validação de Qualidade de Dados**
   - Regras aplicadas:
     - `order_id` não pode ser nulo
     - `amount` deve ser maior que zero
     - `event_date` deve ser válida
   - Implementado com **Great Expectations**.

3. **Relatórios Automáticos de Qualidade**
   - A cada execução, um relatório de validação é gerado.
   - Serve como evidência de confiabilidade dos dados.

4. **Observabilidade Básica**
   - Logging estruturado em JSON.
   - Métricas coletadas:
     - Volume de registros processados
     - Tempo de execução
     - Status da execução (success / failed)

5. **Promoção de Camada**
   - Apenas dados aprovados nas regras de qualidade são gravados na camada Silver.


---


## 🚀 Como executar o projeto
1. **Subir o ambiente Docker:** docker-compose up -d

2. **Gerar dados na camada Bronze:** python app/generate_data.py

3. **Executar o pipeline de qualidade:** python app/pipeline.py

