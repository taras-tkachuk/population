import re
from abc import ABC, abstractmethod
from typing import Iterable, List

import requests
from bs4 import BeautifulSoup

from .models import CountryRecord


class DataSource(ABC):
    @abstractmethod
    def fetch(self) -> List[CountryRecord]:
        raise NotImplementedError


class WikipediaSource(DataSource):
    URL = "https://en.wikipedia.org/w/index.php?title=List_of_countries_by_population_(United_Nations)&oldid=1215058959"

    def fetch(self) -> List[CountryRecord]:
        html = requests.get(
            self.URL,
            timeout=30,
            headers={"User-Agent": "Mozilla/5.0 (compatible; population-bot/0.1)"},
        )
        soup = BeautifulSoup(html.text, "html.parser")
        table = soup.select_one("table.wikitable")
        if not table:
            raise RuntimeError("Data table not found on Wikipedia page")

        records: List[CountryRecord] = []
        rows = table.find_all("tr")
        for row in rows[2:]:
            cells = row.find_all(["td"])

            name = cells[0].find("a")["title"]
            population = cells[2].text.strip().replace(",", "")
            region = cells[4].text.strip()

            try:
                population = int(population)
            except ValueError:
                continue

            obj = CountryRecord(
                name=name,
                population=population,
                region=region
            )
            records.append(obj)
        if not records:
            raise RuntimeError("No rows parsed from Wikipedia table")
        return records


class StatisticsTimesSource(DataSource):
    URL = "https://statisticstimes.com/demographics/countries-by-population.php"

    def fetch(self) -> List[CountryRecord]:
        html = requests.get(
            self.URL,
            timeout=30,
            headers={"User-Agent": "Mozilla/5.0 (compatible; population-bot/0.1)"},
        )
        soup = BeautifulSoup(html.text, "html.parser")
        table = soup.find("table", {"id": "table_id"})
        if not table:
            raise RuntimeError("Data table not found on StatisticsTimes page")

        records: List[CountryRecord] = []
        rows = table.find_all("tr")
        for row in rows[2:-1]:
            cells = row.find_all(["td"])
            name = cells[0].text.strip()
            population = cells[3].text.strip().replace(",", "")
            region = cells[8].text.strip()

            try:
                population = int(population)
            except ValueError:
                continue

            obj = CountryRecord(
                name=name,
                population=population,
                region=region
            )
            records.append(obj)
        if not records:
            raise RuntimeError("No rows parsed from StatisticsTimes table")
        return records
