import httpx
from fastapi import APIRouter

from .store import couriers, offers

router = APIRouter(prefix="/couriers")
ORDERS_URL = "http://tiffin-orders"


@router.put("/{courier_id}/availability")
def set_availability(courier_id: str, body: dict):
    couriers.setdefault(courier_id, {"name": body.get("name", "")})["available"] = body["available"]
    return couriers[courier_id]


@router.get("/{courier_id}/offers")
def list_offers(courier_id: str):
    return offers.get(courier_id, [])


@router.post("/{courier_id}/orders/{order_id}/{step}")
def move(courier_id: str, order_id: str, step: str):
    if step not in ("pickup", "deliver"):
        return {"error": "unknown_step"}
    httpx.post(f"{ORDERS_URL}/orders/{order_id}/{step}").raise_for_status()
    return {"order_id": order_id, "step": step}
