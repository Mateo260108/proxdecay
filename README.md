# `proxdecay`-ES

## INTRODUCCIÓN

Esta librería de Python funciona como un medidor de concentración entre una serie de lugares. Para ello, utiliza una lista de coordenadas (latitud, longitud), el método de Haversine y una fórmula de decaimiento exponencial.

La fórmula empleada para el cálculo es la siguiente:

$$S = \sum_{i=1}^{n} e^{-d_i / \lambda}$$

donde:
- $d_i$ es la distancia calculada mediante Haversine entre el punto de referencia y uno de sus vecinos.
- $\lambda$ es el parámetro de escala o decaimiento aplicado. A mayor $\lambda$, mayor influencia tienen los vecinos más alejados. A la inversa, un $\lambda$ menor reduce la influencia de los vecinos lejanos y da mayor peso a los más cercanos.

## Supuestos y unidades

- **Punto de referencia excluido:** si la coordenada de referencia aparece en la lista de vecinos, no se contabiliza a sí misma.
- **Unidades:** por defecto, tanto la distancia como $\lambda$ se expresan en kilómetros (`km`). Sin embargo, es posible adaptar la librería para trabajar en metros (`m`), convirtiendo tanto las distancias como los parámetros de $\lambda$.

## Métodos y funciones dentro de `proxdecay`

- `haversine`: a partir de dos puntos definidos por sus coordenadas de latitud y longitud, y una unidad de distancia, calcula la distancia entre ellos mediante el método de Haversine.

  **Entradas de la función:**
  ```python
  (
      lat1: float,
      lon1: float,
      lat2: float,
      lon2: float,
      unit: str
  )
  ```
  **Salida:** `float`

- `proximity_score`: calcula el índice de proximidad a partir de un punto de referencia y una lista de coordenadas.

  **Entradas de la función:**
  ```python
  (
      origin: tuple[float, float],
      neighbours: list[tuple[float, float]],
      decay_length: float,
      unit: str
  )
  ```
  **Salida:** `float`

- `batch_proximity_score`: similar a la función anterior, pero calcula el índice de proximidad para cada uno de los puntos de la lista.

  **Entradas de la función:**
  ```python
  (
      places: list[tuple[float, float]],
      decay_length: float,
      unit: str
  )
  ```
  **Salida:** `list`

- `neighbours_within_radius`: utiliza un radio determinado como límite para filtrar y devolver los lugares que se encuentran dentro de esa distancia.

  **Entradas de la función:**
  ```python
  (
      origin: tuple[float, float],
      candidates: list[tuple[float, float]],
      radius: float,
      unit: str,
      include_origin: bool
  )
  ```
  **Salida:** `list`

- `weighted_proximity_score`: utiliza la misma fórmula, pero con una ligera modificación: el peso asignado a cada establecimiento también influye en el resultado.

  $$S_w = \sum_{i=1}^{n} w_i \cdot e^{-d_i / \lambda}$$

  En este caso, $w_i$ representa el peso asignado a cada establecimiento. Este peso puede representar una valoración, popularidad u otra métrica relevante. De esta manera, se tiene en cuenta la importancia relativa de cada negocio, dando mayor prioridad a aquellos con pesos más elevados.

  **Entradas de la función:**
  ```python
  (
      origin: tuple[float, float],
      weighted_neighbours: list[tuple[float, float, float]],
      decay_length: float,
      unit: str
  )
  ```
  **Salida:** `float`


# `proxdecay`-EN

## INTRODUCTION

This Python library functions as a concentration measurement tool for a set of locations. To achieve this, it uses a list of coordinates (latitude, longitude), the Haversine method, and an exponential decay formula.

The formula used for the calculation is:

$$S = \sum_{i=1}^{n} e^{-d_i / \lambda}$$

where:
- $d_i$ is the distance calculated using the Haversine method between the reference point and one of its neighboring points.
- $\lambda$ is the applied scale or decay parameter. The higher the value of $\lambda$, the greater the influence of more distant neighboring points. Conversely, a lower $\lambda$ reduces the influence of distant neighbors and gives greater weight to nearby ones.

## Assumptions and Units

- **Reference point exclusion:** If the reference coordinates are present in the list of neighboring points, they are excluded from the calculation to prevent the reference point from being counted as its own neighbor.
- **Units:** By default, both distance and $\lambda$ are expressed in kilometers (`km`). However, the library can be adapted to work with meters (`m`) by converting both distances and $\lambda$ parameters accordingly.

## Methods and Functions within `proxdecay`

- `haversine`: Takes two points defined by their latitude and longitude coordinates, along with a distance unit, and calculates the distance between them using the Haversine method.

  **Function inputs:**
  ```python
  (
      lat1: float,
      lon1: float,
      lat2: float,
      lon2: float,
      unit: str
  )
  ```
  **Output:** `float`

- `proximity_score`: Calculates the proximity score based on a reference point and a list of coordinates.

  **Function inputs:**
  ```python
  (
      origin: tuple[float, float],
      neighbours: list[tuple[float, float]],
      decay_length: float,
      unit: str
  )
  ```
  **Output:** `float`

- `batch_proximity_score`: Similar to the previous function, but calculates the proximity score for every point in the list.

  **Function inputs:**
  ```python
  (
      places: list[tuple[float, float]],
      decay_length: float,
      unit: str
  )
  ```
  **Output:** `list`

- `neighbours_within_radius`: Uses a specified radius as a boundary to filter and return locations within that distance.

  **Function inputs:**
  ```python
  (
      origin: tuple[float, float],
      candidates: list[tuple[float, float]],
      radius: float,
      unit: str,
      include_origin: bool
  )
  ```
  **Output:** `list`

- `weighted_proximity_score`: Uses the same formula, with one slight modification: the weight assigned to each location also contributes to the final result.

  $$S_w = \sum_{i=1}^{n} w_i \cdot e^{-d_i / \lambda}$$

  In this case, $w_i$ represents the weight assigned to each location. This weight could represent a review score, popularity, or another relevant metric. This allows the relative importance of each business to be taken into account, giving higher priority to those with greater weights.

  **Function inputs:**
  ```python
  (
      origin: tuple[float, float],
      weighted_neighbours: list[tuple[float, float, float]],
      decay_length: float,
      unit: str
  )
  ```
  **Output:** `float`