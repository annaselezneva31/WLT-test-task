from src.http_client_async import WoltHTTPClient, DeliveryOrderCalculator


http_client = WoltHTTPClient(
    base_url='https://consumer-api.development.dev.woltapi.com',
    headers={
        'Accepts': 'application/json',
    }
)
wolt_delivery_calculator = DeliveryOrderCalculator(http_client)

