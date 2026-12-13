# Atlas Quilombola de Abaetetuba

Versão 1.0.0 (dezembro de 2026)

Endereço: https://quilombos-abaetetuba.github.io

Atlas web interativo sobre o uso da terra e o fogo em volta dos oito territórios quilombolas de Abaetetuba, Pará. Mostra dendê (palma de óleo), pastagem, mineração, floresta e focos de calor de 2004 a 2024. Tem página inicial com os principais resultados, mapa com destaque do território escolhido e do seu entorno de 5 km, gráficos ano a ano, comparação entre dois territórios, distância do dendê mais próximo e uma aba de jogos e quiz sobre riscos de fogo e desmatamento.

Produto técnico da dissertação de mestrado "Expansão da dendeicultura e riscos socioambientais: uma análise dos impactos cumulativos de desmatamento e queimadas em territórios quilombolas de Abaetetuba, PA", do Programa de Pós-Graduação em Gestão de Riscos e Desastres Naturais na Amazônia (PPGGRD), Instituto de Geociências, Universidade Federal do Pará.

- Autor: Jonathan Souza da Penha
- Orientador: Prof. Dr. Maurício do Nascimento Moura
- Licença: Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)

## Como abrir

O atlas é uma página web estática. Ele precisa ser servido por um endereço web (por exemplo, GitHub Pages ou um servidor da UFPA), porque lê os arquivos de dados por endereço relativo. Para usar sem internet, por exemplo em escolas e associações, abra o arquivo atlas_offline.html.

## Conteúdo

| Arquivo | O que é |
|---|---|
| index.html | Página do atlas, para publicar num endereço web |
| atlas_offline.html | Versão em arquivo único: abre com dois cliques, sem servidor e sem internet (as letras mudam para a fonte padrão do sistema) |
| dados.json | Série municipal anual e indicadores por território |
| territorios.geojson | Limites dos 8 territórios (ITERPA) com classe de cercamento e densidade de fogo |
| aneis.geojson | Faixa contínua de 0 a 5 km em volta de cada território |
| municipio.geojson | Limite municipal (IBGE) |
| focos.geojson | Focos de calor do satélite de referência, 2004 a 2024 (INPE) |
| camadas/*.png | Manchas de dendê, pastagem e mineração em 2004, 2014 e 2024 (MapBiomas Coleção 9) |
| tabelas/*.csv | Os mesmos números em tabela, separador ponto e vírgula |
| metodo/ | Nota metodológica e scripts de cálculo |
| fotos/ | Fotos da página inicial (não incluídas nesta versão; a página funciona sem elas) |
| leaflet.js | Biblioteca Leaflet 1.9.4 (licença BSD-2), cópia local |

## Como citar

Penha, J.S. da. 2026. Atlas Quilombola de Abaetetuba. Atlas web interativo, versão 1.0.0. Belém, PPGGRD/UFPA. Disponível em: https://quilombos-abaetetuba.github.io.

## Fontes dos dados

- MapBiomas Project. Coleção 9 da série anual de mapas de cobertura e uso da terra do Brasil.
- INPE. Programa Queimadas, focos de calor do satélite de referência.
- ITERPA. Limites dos territórios quilombolas.
- IBGE. Malha municipal 2024.

Os mapas de satélite têm erros de classificação, principalmente em áreas pequenas. Use os números como ordem de grandeza.
