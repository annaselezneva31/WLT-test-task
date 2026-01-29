from fastapi import APIRouter, Query
from typing import Annotated

from src.init import wolt_delivery_calculator
from src.models import ClientAttributes, Response

wolt_router = APIRouter()


@wolt_router.get("/api/v1/delivery-order-price", response_model=Response)
async def get_order_price(query: Annotated[ClientAttributes, Query()]):
    response = await wolt_delivery_calculator.get_delivery_order_info(query.venue_slug, query.cart_value, query.user_lat, query.user_lon)
    return Response(**response)
