# `proxdecay`-ES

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

- `haversine`: a partir de dos puntos en sus coordenadas latitud / longitud y la unidad de distancia, hace el cálculo de la distancia mediante el método de Haversine. Entradas de la función: `lat1, lon1, lat2, lon2, unit`, con output como `float`.

- `proximity_score`: hace el cálculo a partir de un punto y de una lista de coordenadas. Entradas de la función: `origin, neighbours, decay_length, unit`, con output como `float`.

- `batch_proximity_score`: parecido al anterior. Esta vez hace el cálculo para cada uno de los miembros de la lista. Entradas de la función: `places, decay_length, unit`, con output como `list[]`

- `neighbours_within_radius`: utiliza como borde un radio para filtrar los lugares que se encuentran dentro de éste. Entradas de la función: `origin, candidates, radius, unit, include_origin`, con output como `list[]`

- `weighted_proximity_score`: utiliza la misma fórmula, pero con un ligero cambio: ahora, el "peso" de un local influye también en el resultado: 

$$S_w = \sum_{i=1}^{n} w_i \cdot e^{-d_i / \lambda}$$

En este caso, $w_i$ es dicho peso. Este peso puede ser una reseña, popularidad, ... El caso es que se toma en cuenta para añadir más fuerza y dar prioridad a dichos negocios. Inputs de la función: `origin, weighted_neighbours, decay_length, unit`, con output `float`


# `proxdecay`-EN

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

## Methods and Functions within `proxdecay`

- `haversine`: Calculates the distance between two points using their latitude/longitude coordinates and the specified distance unit, applying the Haversine formula. Function inputs: `lat1, lon1, lat2, lon2, unit`. Returns a `float`.

- `proximity_score`: Calculates the proximity score based on a reference point and a list of coordinates. Function inputs: `origin, neighbours, decay_length, unit`. Returns a `float`.

- `batch_proximity_score`: Similar to the previous function, but performs the calculation for every point in the list. Function inputs: `places, decay_length, unit`. Returns a `list[]`.

- `neighbours_within_radius`: Uses a specified radius as a boundary to filter and return locations within that distance. Function inputs: `origin, candidates, radius, unit, include_origin`. Returns a `list[]`.

- `weighted_proximity_score`: Uses the same formula, with one slight modification: the weight assigned to each location also contributes to the final result.

$$S_w = \sum_{i=1}^{n} w_i \cdot e^{-d_i / \lambda}$$

In this case, $w_i$ represents the weight assigned to each location. This weight can represent factors such as reviews, popularity, or other relevant metrics. The idea is to incorporate these factors into the calculation, giving greater influence and priority to businesses with higher weights.

Function inputs: `origin, weighted_neighbours, decay_length, unit`. Returns a `float`.




