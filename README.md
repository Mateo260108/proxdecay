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

...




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

...




