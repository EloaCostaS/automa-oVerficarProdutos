# Automação de Conferência de Anúncios Shopee

## Descrição

Este script foi desenvolvido para automatizar o processo de conferência de anúncios na Shopee, reduzindo drasticamente o tempo necessário para análise manual e eliminando erros causados por digitação ou consultas incorretas.

A automação lê uma planilha Excel contendo os SKUs dos produtos, pesquisa cada item automaticamente na plataforma da Shopee e exibe os resultados para conferência.

Durante a análise, quando um anúncio apresentava necessidade de melhorias, o SKU correspondente podia ser registrado imediatamente, tornando o processo rápido, confiável e organizado.

## Benefícios Obtidos

* Redução significativa do tempo de trabalho.
* Eliminação de erros de digitação de SKU.
* Processo padronizado e repetível.
* Maior produtividade na revisão de anúncios.
* Possibilidade de analisar centenas de produtos com mínimo esforço operacional.

## Funcionamento

1. O usuário informa a linha inicial da planilha.
2. O script aguarda alguns segundos para que a aba da Shopee seja posicionada na tela.
3. Os SKUs são lidos da coluna H da planilha.
4. Para cada SKU:

   * O campo de pesquisa da Shopee é selecionado.
   * O conteúdo anterior é apagado.
   * O SKU é inserido automaticamente.
   * A busca é executada.
   * O sistema aguarda alguns segundos para conferência visual do anúncio.
5. O processo continua até o final da planilha.

## Tecnologias Utilizadas

* Python
* Pandas
* PyAutoGUI
* Pyperclip

## Estrutura Esperada

Arquivo:

```text
DepositoAtualizado.xlsx
```

Coluna utilizada:

```text
Coluna H → SKU do produto
```

## Configurações

As principais configurações podem ser alteradas diretamente no código:

```python
X_PESQUISA = 330
Y_PESQUISA = 390

TEMPO_ENTRE_ACOES = 1
TEMPO_CONFERENCIA = 5
```

### Descrição

* `X_PESQUISA` e `Y_PESQUISA`: coordenadas do campo de pesquisa da Shopee.
* `TEMPO_ENTRE_ACOES`: intervalo entre ações automáticas.
* `TEMPO_CONFERENCIA`: tempo para análise manual de cada anúncio.

## Resultado

A automação permitiu transformar uma tarefa repetitiva e suscetível a erros em um processo rápido, confiável e praticamente sem falhas, possibilitando a revisão de grandes volumes de anúncios com total precisão na identificação dos SKUs analisados.
