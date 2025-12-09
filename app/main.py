import sys

from .config import settings
from .db import Database
from .services import GetDataService, PrintDataService, SourceFactory


def main() -> None:
    command = sys.argv[1]
    db = Database(settings.database_url)

    if command == "get_data":
        service = GetDataService(db, SourceFactory.build())
        count = service.run()
        print(f"Saved {count} rows")
    elif command == "print_data":
        service = PrintDataService(db)
        for line in service.run():
            print(line)


if __name__ == "__main__":
    main()

