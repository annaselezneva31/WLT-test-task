from aiohttp import ClientSession
from geopy.distance import distance, lonlat

from src.http_utils import make_http_request
from src.exceptions import WoltDistanceTooFarException, WoltNotValidParamsException

class HttpClient:
    def __init__(self,base_url: str, headers: dict):
        self.base_url = base_url
        self.headers = headers
        self._session = None

    async def initialize_session(self):
        if self._session is None:
            self._session = ClientSession(
                base_url = self.base_url,
                headers = self.headers
            )

    async def get_coordinates(self, venue_slug: str) -> dict:
        pass

    async def get_dynamic_info(self, venue_slug: str) -> dict:
        pass


class WoltHTTPClient(HttpClient):
    async def get_coordinates(self, venue_slug: str) -> dict:
        await self.initialize_session()
        endpoint = f'/home-assignment-api/v1/venues/{venue_slug}/static'
        return await make_http_request(self._session, 'GET', endpoint)

    async def get_dynamic_info(self, venue_slug: str) -> dict:
        await self.initialize_session()
        endpoint = f'/home-assignment-api/v1/venues/{venue_slug}/dynamic'
        return await make_http_request(self._session, 'GET', endpoint)



class DeliveryOrderCalculator:
    def __init__(self, http_client: HttpClient):
        self.http_client = http_client
        self.small_order_surcharge = 0
        self.cart_value = 0
        self.fee = 0
        self.distance = 0

    async def _get_venue_coordinates(self, venue_slug: str):
        coord_wolt = await self.http_client.get_coordinates(venue_slug)
        return coord_wolt['venue_raw']['location']['coordinates']

    async def _get_venue_delivery_info(self, venue_slug: str):
        delivery_info = await self.http_client.get_dynamic_info(venue_slug)
        order_minimum_no_surcharge = delivery_info['venue_raw']['delivery_specs']['order_minimum_no_surcharge']
        base_price = delivery_info['venue_raw']['delivery_specs']['delivery_pricing']['base_price']
        distance_ranges = delivery_info['venue_raw']['delivery_specs']['delivery_pricing']['distance_ranges']
        return order_minimum_no_surcharge, base_price, distance_ranges

    def _calculate_fee_and_total_price(self, distance_ranges, base_price):
        a, b = 0, 0
        for dist in distance_ranges:
            if dist['min'] <= self.distance < dist['max']:
                a = dist['a']
                b = dist['b']
                break
        self.fee = round(base_price + a + b * self.distance / 10)
        total_price = self.cart_value + self.small_order_surcharge + self.fee
        return total_price

    async def get_delivery_order_info(self, venue_slug, cart_value, user_lat, user_lon):
        coord_wolt = await self._get_venue_coordinates(venue_slug)
        min_no_surcharge, base_price, distance_ranges = await self._get_venue_delivery_info(venue_slug)

        self.cart_value = int(cart_value)
        self.distance = distance((user_lat, user_lon), lonlat(*coord_wolt)).m

        if distance_ranges[-1]['min'] <= self.distance:
            raise WoltDistanceTooFarException(self.distance, distance_ranges[-1]['min'])

        if self.cart_value < min_no_surcharge:
            self.small_order_surcharge = min_no_surcharge - self.cart_value

        total_price = self._calculate_fee_and_total_price(distance_ranges, base_price)

        return {
            'total_price': total_price,
            'small_order_surcharge': self.small_order_surcharge,
            'cart_value': self.cart_value,
            'delivery': {
                'fee': self.fee,
                'distance': self.distance,
            }
        }





