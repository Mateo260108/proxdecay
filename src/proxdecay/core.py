import math

Coordinate = tuple[float, float]
WeightedCoordinate = tuple[float, float, float]


def haversine(
    lat1: float,
    lon1: float,
    lat2: float,
    lon2: float,
    unit: str = "km",
) -> float:

    scale = 1.0 if unit == "km" else 1000.0
    earth_radius = 6371.0 * scale

    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)

    a = (
        math.sin(dphi / 2) ** 2
        + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
    )
    return 2.0 * earth_radius * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))


def proximity_score(
    origin: Coordinate,
    neighbors: list[Coordinate],
    decay_length: float = 1.0,
    unit: str = "km",
) -> float:
    
    if decay_length <= 0:
        raise ValueError("decay_length must be greater than 0.")

    lat, lon = origin
    score = 0.0

    for rlat, rlon in neighbors:
        distance = haversine(lat, lon, rlat, rlon, unit=unit)
        if distance > 0:
            score += math.exp(-distance / decay_length)

    return score


def batch_proximity_score(
    places: list[Coordinate],
    decay_length: float = 1.0,
    unit: str = "km",
) -> list[float]:
    
    if decay_length <= 0:
        raise ValueError("decay_length must be greater than 0.")

    scores = []
    for place in places:
        scores.append(
            proximity_score(
                origin=place,
                neighbors=places,
                decay_length=decay_length,
                unit=unit,
            )
        )
    return scores


def neighbors_within_radius(
    origin: Coordinate,
    candidates: list[Coordinate],
    radius: float,
    unit: str = "km",
    include_origin: bool = False,
) -> list[Coordinate]:
    
    if radius < 0:
        raise ValueError("radius must be greater than or equal to 0.")

    lat, lon = origin
    filtered: list[Coordinate] = []

    for clat, clon in candidates:
        distance = haversine(lat, lon, clat, clon, unit=unit)
        if not include_origin and distance == 0:
            continue
        if distance <= radius:
            filtered.append((clat, clon))

    return filtered


def weighted_proximity_score(
    origin: Coordinate,
    weighted_neighbors: list[WeightedCoordinate],
    decay_length: float = 1.0,
    unit: str = "km",
) -> float:
    
    if decay_length <= 0:
        raise ValueError("decay_length must be greater than 0.")

    lat, lon = origin
    score = 0.0

    for nlat, nlon, weight in weighted_neighbors:
        if weight < 0:
            raise ValueError("weight must be greater than or equal to 0.")
        distance = haversine(lat, lon, nlat, nlon, unit=unit)
        if distance > 0:
            score += weight * math.exp(-distance / decay_length)

    return score