# `proxdecay` (ES)

## INTRODUCCIÓN

Esta librería de Python se encarga de funcionar como un medidor de concentración entre una serie de lugares. Lo hace mediante una lista de coordenadas (latitud, longitud) y mediante Haversine y una fórmula de decaimiento exponencial. 

La fórmula empleada para el cálculo es la siguiente:

$$S = \sum_{i=1}^{n} e^{-d_i / \lambda}$$

donde:
- $d_i$ es la distancia medida con Haversine entre el punto de referencia y uno de los vecinos
- $\lambda$ es el parámetro de escala o decaimiento aplicado. A mayor $\lambda$, más influencia tienen los vecinos vecinos más alejados. Lo mismo ocurre a la inversa: un $\lambda$ menor significa una menor influencia de vecinos lejanos y mayor peso de los cercanos.

## Supuestos y unidades

- **Punto de referencia excluido:** si la coordenada de referencia aparece en la lista de vecinos, no se contabiliza a sí misma.
- **Unidades:** por defecto la distancia y $\lambda$ se expresan en kilómetros (`km`), aunque es posible adaptarlo a metros (`m`), conviertiendólo todo: distancias y parámetros de $\lambda$.

## Métodos y funciones dentro de `proxdecay`

- `haversine`: a partir de dos puntos en sus coordenadas latitud / longitud y la unidad de distancia, hace el cálculo de la distancia mediante el método de Haversine. 
Entradas de la función: 
(
    lat1: `float`,
    lon1: `float`,
    lat2: `float`,
    lon2: `float`, 
    unit: `str`
)
con output como `float`.

- `proximity_score`: hace el cálculo a partir de un punto y de una lista de coordenadas. 
Entradas de la función: 
(
    origin: `tuple[float, float])`, 
    neighbours: `list[tuple[float, float]]`, 
    decay_length: `float`,
    unit: `str`
)
con output como `float`.

- `batch_proximity_score`: parecido al anterior. Esta vez hace el cálculo para cada uno de los miembros de la lista. 
Entradas de la función: 
(
    places:`list[tuple[float, float]]`, 
    decay_length: `float`,
    unit: `str`
)
con output como `list[]`.

- `neighbours_within_radius`: utiliza como borde un radio para filtrar los lugares que se encuentran dentro de éste. 
Entradas de la función: 
(
    origin: `tuple[float, float]`, 
    candidates: `list[tuple[float, float]]`, 
    radius: `float`, 
    unit: `str`,
    include_origin: `bool`
) 
con output como `list[]`.

- `weighted_proximity_score`: utiliza la misma fórmula, pero con un ligero cambio: ahora, el "peso" de un local influye también en el resultado: 

$$S_w = \sum_{i=1}^{n} w_i \cdot e^{-d_i / \lambda}$$

En este caso, $w_i$ es dicho peso. Este peso puede ser una reseña, popularidad, ... El caso es que se toma en cuenta para añadir más fuerza y dar prioridad a dichos negocios. 
Entradas de la función: 
(
    origin: `tuple[float, float]`, 
    weighted_neighbours: `list[tuple[float, float, float]]`, 
    decay_length: `float`, 
    unit: `str` 
)
con output `float`.


# `proxdecay` (EN)

## INTRODUCTION

This Python library is designed to measure the concentration of a set of locations. It does so using a list of coordinates (latitude, longitude), the Haversine formula, and an exponential decay function.

The formula used for the calculation is:

$$S = \sum_{i=1}^{n} e^{-d_i / \lambda}$$

where:
- $d_i$ is the Haversine distance between the reference point and one of its neighboring points.
- $\lambda$ is the scale or decay parameter. The higher the value of $\lambda$, the greater the influence of more distant neighboring points. Conversely, a lower $\lambda$ reduces the influence of distant neighbors and gives greater weight to nearby ones.

## Assumptions and Units

- **Reference point exclusion:** If the reference coordinates are present in the list of neighboring points, they are excluded from the calculation to prevent the reference point from being counted as its own neighbor.
- **Units:** By default, both distance and $\lambda$ are expressed in kilometers (`km`). However, the library can be adapted to use meters (`m`) by converting both distances and $\lambda$ parameters accordingly.

## Methods and functions within `proxdecay`

- `haversine`: given two points defined by their latitude / longitude coordinates and the distance unit, calculates the distance using the Haversine method. 
Function inputs: 
(
    lat1: `float`,
    lon1: `float`,
    lat2: `float`,
    lon2: `float`, 
    unit: `str`
)
with output as `float`.

- `proximity_score`: performs the calculation based on one point and a list of coordinates. 
Function inputs: 
(
    origin: `tuple[float, float])`, 
    neighbours: `list[tuple[float, float]]`, 
    decay_length: `float`,
    unit: `str`
)
with output as `float`.

- `batch_proximity_score`: similar to the previous one. This time, it performs the calculation for each member of the list. 
Function inputs: 
(
    places:`list[tuple[float, float]]`, 
    decay_length: `float`,
    unit: `str`
)
with output as `list[]`.

- `neighbours_within_radius`: uses a radius as a boundary to filter the locations that fall within it. 
Function inputs: 
(
    origin: `tuple[float, float]`, 
    candidates: `list[tuple[float, float]]`, 
    radius: `float`, 
    unit: `str`,
    include_origin: `bool`
) 
with output as `list[]`.

- `weighted_proximity_score`: uses the same formula, but with a slight change: now, the "weight" of a business also influences the result: 

$$S_w = \sum_{i=1}^{n} w_i \cdot e^{-d_i / \lambda}$$

In this case, $w_i$ is that weight. This weight can represent a review score, popularity, ... The idea is to take it into account to increase the influence and give priority to those businesses. 
Function inputs: 
(
    origin: `tuple[float, float]`, 
    weighted_neighbours: `list[tuple[float, float, float]]`, 
    decay_length: `float`, 
    unit: `str` 
)
with output `float`.




