from dataclasses import dataclass


@dataclass
class CountryRecord:
    name: str
    region: str
    population: int

