from .store import couriers, offers


def on_order_event(event: dict) -> None:
    if event["type"] != "order.ready":
        return
    for courier_id, courier in couriers.items():
        if courier["available"]:
            offers.setdefault(courier_id, []).append(event["order_id"])
