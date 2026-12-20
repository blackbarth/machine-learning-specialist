# Cálculo de Métricas de Avaliação de Aprendizado

Projeto desenvolvido para o desafio **Cálculo de Métricas de Avaliação de Aprendizado** da [DIO (Digital Innovation One)](https://www.dio.me/).

O objetivo é calcular e exibir as principais métricas de avaliação de modelos de classificação em Machine Learning — **Sensibilidade (Recall)**, **Especificidade**, **Acurácia**, **Precisão** e **F-score** — a partir dos valores de uma matriz de confusão, utilizando Python puro.

---

## O que é a Matriz de Confusão?

A matriz de confusão é uma tabela que compara as previsões feitas por um modelo de classificação com os valores reais, dividindo os resultados em quatro categorias:

| Sigla | Nome | Significado |
| :--- | :--- | :--- |
| **VP** | Verdadeiro Positivo | O modelo previu **positivo** e o valor real era **positivo**. |
| **VN** | Verdadeiro Negativo | O modelo previu **negativo** e o valor real era **negativo**. |
| **FP** | Falso Positivo | O modelo previu **positivo**, mas o valor real era **negativo** (Erro Tipo I). |
| **FN** | Falso Negativo | O modelo previu **negativo**, mas o valor real era **positivo** (Erro Tipo II). |

O total de amostras analisadas é representado por $N = VP + VN + FP + FN$.

---

## Fórmulas Implementadas

| Métrica | Fórmula | O que mede |
| :--- | :--- | :--- |
| **Sensibilidade (S)** | $$\frac{VP}{VP + FN}$$ | Capacidade do modelo de identificar corretamente os casos positivos (também chamada de *Recall*). |
| **Especificidade** | $$\frac{VN}{FP + VN}$$ | Capacidade do modelo de identificar corretamente os casos negativos. |
| **Acurácia** | $$\frac{VP + VN}{N}$$ | Proporção geral de acertos do modelo em relação ao total de previsões. |
| **Precisão (P)** | $$\frac{VP}{VP + FP}$$ | Entre todos os casos previstos como positivos, quantos realmente eram positivos. |
| **F-score** | $$2 \times \frac{P \times S}{P + S}$$ | Média harmônica entre Precisão e Sensibilidade, útil para dados desbalanceados. |

---

## Estrutura do Projeto

```text
.
├── metricas.py   # Script principal com as funções de cálculo e exibição do relatório
└── metricas.md     # Documentação do projeto