from fastapi.testclient import TestClient
# import sys
# sys.path.append('../')

from src.main import app
from src.http_client_async import HttpClient, DeliveryOrderCalculator


client = TestClient(app)

class MockHttpClient(HttpClient):
    async def get_coordinates(self, venue_slug: str) -> dict:
        return {'venue_raw':
            {
                "location": {
                    "bbox": None,
                    "type": "Point",
                    "coordinates": [
                        24.92813512,
                        60.17012143
                    ]
                },
            }
        }

    async def get_dynamic_info(self, venue_slug: str) -> dict:
        return {'venue_raw':
            {
                "delivery_specs": {
                    {
                        "base_price": 190,
                        "price_ranges": [
                            {
                                "min": 0,
                                "max": 1000,
                                "a": 1000,
                                "b": -1,
                                "flag": None,
                                "custom_distance_ranges": None
                            },
                            {
                                "min": 1000,
                                "max": 0,
                                "a": 0,
                                "b": 0,
                                "flag": None,
                                "custom_distance_ranges": None
                            }
                        ],
                        "distance_ranges": [
                            {
                                "min": 0,
                                "max": 500,
                                "a": 0,
                                "b": 0,
                                "flag": None
                            },
                            {
                                "min": 500,
                                "max": 1000,
                                "a": 100,
                                "b": 0,
                                "flag": None
                            },
                            {
                                "min": 1000,
                                "max": 1500,
                                "a": 200,
                                "b": 0,
                                "flag": None
                            },
                            {
                                "min": 1500,
                                "max": 2000,
                                "a": 200,
                                "b": 1,
                                "flag": None
                            },
                            {
                                "min": 2000,
                                "max": 0,
                                "a": 0,
                                "b": 0,
                                "flag": None
                            }
                        ],
                },
            }
            },
        }


async def request_main(venue_slug: str, cart_value: int, user_lat:float, user_lon:float):
    mock_http_client = MockHttpClient(base_url='', headers={})
    delivery_order_calc = DeliveryOrderCalculator(mock_http_client)

    response = await delivery_order_calc.get_delivery_order_info(
        venue_slug=venue_slug,
        cart_value=cart_value,
        user_lat=user_lat,
        user_lon=user_lon,
    )
    return response


async def test_main():
    result = await request_main(
        venue_slug='home-assignment-venue-helsinki',
        cart_value=1000,
        user_lat=60.17094,
        user_lon=24.93087
    )
    assert "total_price" in result

# def test_main():
#     response = client.get("/api/v1/delivery-order-price", params={
#         'venue_slug': 'home-assignment-venue-helsinki',
#         'cart_value': 1000,
#         'user_lat': 60.17094,
#         'user_lon': 24.93087,
# })
#     assert response.status_code == 200

#     response = client.get("/api/v1/delivery-order-price", params={
#         'venue_slug': 'home-assignment-venue-helsinki',
#         'cart_value': 1000,
#         'user_lat': 60.17094,
#         'user_lon': 24.93087,
# })