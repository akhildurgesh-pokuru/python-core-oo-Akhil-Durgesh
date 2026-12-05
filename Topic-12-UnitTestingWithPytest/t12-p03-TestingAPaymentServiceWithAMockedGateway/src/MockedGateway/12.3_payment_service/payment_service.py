
class GatewayTimeout(Exception):
    pass


class PaymentService:
    def __init__(self, gateway):
        self.gateway = gateway

    def pay(self, amount, token):
        for attempt in range(3):
            try:
                response = self.gateway.charge(amount, token)

                if response.get("status") == "ok":
                    return "PAID"

                return "FAILED"

            except GatewayTimeout:
                # Retry until three attempts are completed
                if attempt == 2:
                    return "FAILED"

        return "FAILED"
