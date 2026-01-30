# Wolt 2025 Backend Engineering Internship
<a href="https://github.com/woltapp/backend-internship-2025">Description of the task</a>

Language: python
Tools: FastAPI, aiohttp, uvicorn, pydantic, Docker

Result: endpoint (GET /api/v1/delivery-order-price) that calculates total order price with delivery that depends on user location and initial order price

Input: 
- venue_slug (string): The unique identifier (slug) for the venue from which the delivery order will be placed
- cart_value: (integer): The total value of the items in the shopping cart
- user_lat (number with decimal point): The latitude of the user's location
- user_lon (number with decimal point): The longitude of the user's location

Output:
```
{
  "total_price": 1190,
  "small_order_surcharge": 0,
  "cart_value": 1000,
  "delivery": {
    "fee": 190,
    "distance": 177
  }
}
```
