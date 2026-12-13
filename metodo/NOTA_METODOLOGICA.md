# Nota metodológica do Atlas dos quilombos de Abaetetuba (v1.0.0)

## Área e unidades de análise

Oito territórios quilombolas de Abaetetuba, Pará, com limites do ITERPA: Bom Remédio, Ilhas de Abaetetuba, Laranjituba e África II, Programa Raízes, Quilombo Caeté, Ramal do Piratuba, Samaúma e São Jorge. Para cada território foram analisados o interior e o entorno, definido como a faixa contínua de 0 a 5 km em volta do limite, sem contar o próprio território. O entorno inclui a parte que fica fora do município.

Os cálculos de área foram feitos em SIRGAS 2000 / UTM zona 22S (EPSG:31982).

## Uso e cobertura da terra

Fonte: MapBiomas, Coleção 9, resolução de 30 m. Classes usadas: dendê (35), pastagem (15), mineração (30), formação florestal (3) e floresta alagável (6).

- Os recortes de 2004, 2014 e 2024 foram reprojetados para EPSG:31982 com reamostragem pelo vizinho mais próximo e pixel de 30 m.
- A área de cada classe é a contagem de pixels multiplicada por 0,09 ha.
- Floresta perdida no entorno = floresta (classes 3 e 6) em 2004 menos floresta em 2024.
- A série anual de 2005 a 2024 é do município inteiro e vem das estatísticas do MapBiomas para Abaetetuba.
- Nas camadas do mapa, os anos sem mapa próprio mostram o mapa mais próximo: 2004 (até 2008), 2014 (2009 a 2018) e 2024 (2019 em diante).

Classe de cercamento pelo dendê em 2024: alto, mais de 100 ha de dendê no entorno; médio, até 100 ha; baixo, sem dendê no entorno.

## Fogo

Fonte: INPE, Programa Queimadas, focos do satélite de referência de 2004 a 2024. Contagens anuais dentro do território e na faixa de 0 a 5 km. A densidade de fogo é o número de focos por mil hectares por ano no período de 2005 a 2024, com intervalo de confiança de Poisson: 1,13 dentro dos territórios, 0,89 no entorno e 0,64 na área de controle, a mais de 5 km.

## Limitações

- Erros de classificação do MapBiomas, maiores em manchas pequenas e na separação entre pastagem e campo natural.
- Focos de calor indicam detecção de calor pelo satélite, não a área queimada nem a causa do fogo.
- As faixas de 5 km de territórios vizinhos se sobrepõem; os valores por território não devem ser somados.

## Scripts

- calculo_entorno_5km.py: áreas por classe no território e no entorno, e geração das camadas PNG.
- calculo_dende_faixas.py: dendê nas faixas de 0 a 1, 1 a 3 e 3 a 5 km.

Os scripts usam Python com geopandas, rasterio, numpy e Pillow. Os caminhos de arquivo apontam para o ambiente de processamento original e devem ser ajustados.
