from dataclasses import dataclass, field


@dataclass
class Patient:
    name: str
    age: int
    allergies: list = field(default_factory=list)


p1 = Patient('Asha', 34)

p1.allergies.append('penicillin')

p2 = Patient('Ravi', 41)

print(p1)
print(p2.allergies)