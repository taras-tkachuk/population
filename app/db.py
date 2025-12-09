import psycopg2
from psycopg2.extras import execute_values


class Database:
    def __init__(self, url: str) -> None:
        self.url = url

    def connect(self):
        return psycopg2.connect(self.url)

    def init_schema(self) -> None:
        with self.connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    CREATE TABLE IF NOT EXISTS countries (
                        id SERIAL PRIMARY KEY,
                        name TEXT NOT NULL,
                        region TEXT NOT NULL,
                        population BIGINT NOT NULL
                    );
                    """
                )
                conn.commit()

    def replace_countries(self, records) -> None:
        with self.connect() as conn:
            with conn.cursor() as cur:
                cur.execute("TRUNCATE TABLE countries;")
                execute_values(
                    cur,
                    "INSERT INTO countries (name, region, population) VALUES %s",
                    [(r.name, r.region, r.population) for r in records],
                )
                conn.commit()

    def fetch_region_stats(self):
        with self.connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT
                        c.region,
                        SUM(c.population) AS total_population,
                        (SELECT name FROM countries c2 WHERE c2.region = c.region ORDER BY c2.population DESC, c2.name LIMIT 1) AS largest_country,
                        (SELECT population FROM countries c2 WHERE c2.region = c.region ORDER BY c2.population DESC, c2.name LIMIT 1) AS largest_population,
                        (SELECT name FROM countries c3 WHERE c3.region = c.region ORDER BY c3.population ASC, c3.name LIMIT 1) AS smallest_country,
                        (SELECT population FROM countries c3 WHERE c3.region = c.region ORDER BY c3.population ASC, c3.name LIMIT 1) AS smallest_population
                    FROM countries c
                    GROUP BY c.region
                    ORDER BY c.region;
                    """
                )
                return cur.fetchall()
