import csv
import os
from typing import Type
from data.basic.model import Entity


class CSVHandler:
    @staticmethod
    def read(entity_type: Type[Entity],
             path: str,
             file_name: str = None,
             extension: str = ".csv",
             delimiter: str = ";") -> list[Entity]:
        if file_name is None:
            file_name = entity_type.collection_name()

        with open(os.path.join(path, file_name + extension), encoding="utf-8", newline="") as file:
            rows = csv.DictReader(file, delimiter=delimiter)
            entities = []
            for row in rows:
                seq = [row[name] for name in entity_type.field_names()]
                entities.append(entity_type.from_sequence(seq))
            return entities

    @staticmethod
    def write(entities: list[Entity],
              path: str,
              file_name: str = None,
              extension: str = ".csv",
              delimiter: str = ";") -> None:
        if file_name is None:
            file_name = entities[0].collection_name()

        with open(os.path.join(path, file_name + extension), "w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=entities[0].field_names(), delimiter=delimiter)
            writer.writeheader()
            for entity in entities:
                writer.writerow(entity.__dict__)