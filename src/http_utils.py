from src.exceptions import WoltAPINotAvailableException, WoltWrongSlugException
import json

async def make_http_request(session, method, endpoint):
    async with session.request(method, endpoint) as response:
        try:
            api_response = await response.json()
        except json.decoder.JSONDecodeError:
            raise WoltAPINotAvailableException()

        if 'message' in api_response and 'No venue with slug of' in api_response['message']:
            raise WoltWrongSlugException(api_response['message'])

        if response.status > 399:
            raise WoltAPINotAvailableException()

        return api_response

"""
def validate_client_input(**kwargs):
    try:
        ClientAttributes(kwargs)
    except ValidationError as e:
        message = ''
        for error in e.errors():
            message += 'Input error: ' + error['loc'][0] + ' - ' + error['msg'] + '\n'
        return False, message
    else:
        return True, 'input is valid'

"""

