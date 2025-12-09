from typing import List

from .config import settings
from .db import Database
from .models import CountryRecord
from .sources import DataSource, StatisticsTimesSource, WikipediaSource


class SourceFactory:
    @staticmethod
    def build() -> DataSource:
        if settings.source == "stat":
            return StatisticsTimesSource()
        return WikipediaSource()


class GetDataService:
    def __init__(self, db: Database, source: DataSource) -> None:
        self.db = db
        self.source = source

    def run(self) -> int:
        self.db.init_schema()
        records = self.source.fetch()
        self.db.replace_countries(records)
        return len(records)


class PrintDataService:
    def __init__(self, db: Database) -> None:
        self.db = db

    def run(self) -> List[str]:
        rows = self.db.fetch_region_stats()
        lines = []
        for region, total, largest_name, largest_pop, smallest_name, smallest_pop in rows:
            lines.append(
                f"{region}\n{total}\n{largest_name}\n{largest_pop}\n{smallest_name}\n{smallest_pop}"
            )
        return lines

