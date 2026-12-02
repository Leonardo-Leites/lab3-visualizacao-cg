# Relatório

> [!CAUTION]
>
> - Você <ins>**não**</ins> **pode utilizar ferramentas de IA para escrever este relatório**.

## Identificação

- **Nome**: <mark>`Leonardo Leites`</mark>
- **Cartão UFRGS:** <mark>`338804`</mark>

## Dados utilizados

> [!IMPORTANT]
>
> - Os dados utilizados devem ser informados como **links** para as fontes originais.
> - Se houver mais de um conjunto de dados, liste todos separadamente.
> - Para cada conjunto de dados, inclua também uma **descrição curta** explicando os dados.

1. **Dataset 1**: <mark>`https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels-monthly-means?tab=download`</mark>
    * **Descrição curta**: <mark>`ERA5 monthly averaged data on single levels from 1940 to present, do Copernicus Climate Data Store. Produto Monthly averaged reanalysis e a variável Total precipitation. Com o período de jan/1940 a out/2026 e região 27,5–31°S × 50–54,5°W, que é o RS inteiro e arredores.`</mark>
3. ...

## Código-fonte da visualização

> [!IMPORTANT]
>
> - Indique abaixo onde está, dentro deste repositório, o código-fonte usado para gerar a visualização.

- **Arquivo principal**: <mark>`plot_enchente.ipynb`</mark>
- **Arquivos complementares (se houver)**: <mark>`<preencher>`</mark>

## Imagem da visualização gerada

> [!IMPORTANT]
>
> - Insira aqui uma imagem da visualização criada por você. Troque `imagem-da-visualizacao.png` pelo caminho correto do arquivo no repositório. 
> - Se você criou alguma visualização interativa, então descreva aqui como acessá-la. Por exemplo, se for uma página HTML, coloque o link, ou se for uma visualização 3D, descreva como compilar e executar o código. 

<mark>`<preencher abaixo>`</mark>

![Visualização resultante](vis-enchente-guaiba.png)

## Descrição da visualização

### Legenda (*caption*)

> [!IMPORTANT]
>
> - Escreva um texto curto explicando como interpretar a visualização. Descreva os elementos visuais, eixos, cores, símbolos ou interações relevantes.
> - Este texto seria a legenda (*caption*) que acompanharia a figura em uma publicação, por exemplo.

<mark>`A visualização mostra o excesso de precipitação acumulado no estado do RS-BR por temporada. O eixo y mostra quanto choveu acima (+) ou abaixo (−) do normal, somando mês a mês desde julho. O normal é a média de cada mês em 1991–2020, e o zero significa chuva normal. Linha tracejada verde, temos o acúmulo de precipitação na temporada 1940–41, que contém a enchente de 1941. Em amarelo, rosa e laranja outros grandes períodos de alta precipitação na região. Linha azul escuro contínua é a temporada 2023–24. período da enchente de 2024. E as linhas cinza são todas as demais temporadas, de 1940–41 a 2024–25. Algumas terminam bem acima do normal, outras bem abaixo`</mark>

### Conclusão demonstrada pela visualização

> [!IMPORTANT]
>
> - Escreva uma conclusão curta sobre os dados com base na visualização.
> - Explique qual insight, padrão ou tendência pode ser observado.

<mark>`A sequência de eventos chuvosos pode ser tão importante quanto o volume total precipitado. Chuvas persistentes podem contribuir para a saturaçao do solo e reduzir a capacidade de absorção de água, embora isso não possa ser demonstrado diretamente pelo gráfico.

Em 1997–98 ocorreu um acúmulo de  +1.048mm acima do normal até maio, o maior valor do gráfico. Em 2023–24, foram  +792mm até maio, período associado a grande enchente de 2024.
A diferença entre as duas temporadas aparece principalmente na distribuição desse excedente. Em 1997–98, o excesso foi acumulado gradualmente. Até março, já eram aproximadamente +800mm. Em 2023–24, eram aproximadamente +500mm até março, mas abril e maio apresentaram o maior excedente combinado de toda a série, com +316mm acima do normal. Ou seja, 2024 combinou um excedente acumulado anteriormente com um novo período acima do normal.

Assim, uma quantidade maior de chuva acumulada não significa necessariamente uma inundação mais severa. O gráfico mostra o papel da distribuição ao longo do tempo, mas não permite sozinho, estabelecer uma relação direta com a saturação do solo ou com a severidade da inundação.

É importante destacar que os dados do ERA5 apresentam limitações. O gráfico apresenta a temporada 1940–41, associada a grande enchente histórica de 1941. Entretanto, os dados do ERA5 provavelmente subestimam a precipitação desse período, devido a menor disponibilidade de observações. Portanto, não é possível concluir que a enchente de 1941 ocorreu sem excesso de chuva nos meses anteriores.`</mark>
