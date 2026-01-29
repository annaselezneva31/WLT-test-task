from pydantic import BaseModel, PositiveInt
from pydantic_extra_types.coordinate import Longitude, Latitude

class ClientAttributes(BaseModel):
    venue_slug: str
    cart_value: PositiveInt
    user_lat: Longitude
    user_lon: Latitude

class Response(BaseModel):
    total_price: PositiveInt
    small_order_surcharge: int
    cart_value: PositiveInt
    delivery: dict
