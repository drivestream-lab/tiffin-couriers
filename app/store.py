couriers: dict[str, dict] = {}  # id -> {"name", "available"}
offers: dict[str, list[str]] = {}  # courier id -> order ids ready for pickup
