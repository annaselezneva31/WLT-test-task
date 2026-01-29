# Error 1 - API not available
# Error 2 - wrong slug from client
# Error 3 - distance too far, 400
# Error 4 - cart_value not int or negative
# Error 5 - coords not valid


class WoltBaseException(Exception):
    pass

class WoltAPINotAvailableException(WoltBaseException):
    pass

class WoltWrongSlugException(WoltBaseException):
    def __init__(self, message):
        self.message = message

class WoltDistanceTooFarException(WoltBaseException):
    def __init__(self, distance, max_delivery_distance):
        self.distance = distance
        self.max_delivery_distance = max_delivery_distance

class WoltNotValidParamsException(WoltBaseException):
    def __init__(self, message):
        self.message = message