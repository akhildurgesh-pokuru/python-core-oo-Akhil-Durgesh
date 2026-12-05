
from abc import ABC, abstractmethod


class Policy(ABC):

    def premium(self):
        base = self.base_premium()
        risk = self.risk_loading()
        discount = self.discounts()

        return base + risk - discount

    @abstractmethod
    def base_premium(self):
        pass

    @abstractmethod
    def risk_loading(self):
        pass

    @abstractmethod
    def discounts(self):
        pass


class HealthPolicy(Policy):

    def __init__(self, age, sum_insured, smoker):
        self.age = age
        self.sum_insured = sum_insured
        self.smoker = smoker

    def base_premium(self):
        return self.sum_insured * 0.01

    def risk_loading(self):
        base = self.base_premium()
        loading = 0

        if self.age >= 40:
            loading += base * 0.20

        if self.smoker:
            loading += base * 0.30

        return loading

    def discounts(self):
        return 0


class MotorPolicy(Policy):

    def __init__(self, idv, ncb_pct):
        self.idv = idv
        self.ncb_pct = ncb_pct

    def base_premium(self):
        return self.idv * 0.03

    def risk_loading(self):
        return 0

    def discounts(self):
        return self.base_premium() * self.ncb_pct / 100


# Main Program

health = HealthPolicy(
    age=45,
    sum_insured=500000,
    smoker=True
)

motor = MotorPolicy(
    idv=600000,
    ncb_pct=20
)

print(health.premium())
print(motor.premium())
