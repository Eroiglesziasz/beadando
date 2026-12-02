import json
import os
from typing import Type
from data.basic.model import Entity


class JSONHandler:
    @staticmethod
    def read(entity_type: Type[Entity],
             path: str,
             file_name: str = None,
             extension: str = ".json") -> list[Entity]:
        if file_name is None:
            file_name = entity_type.collection_name()

        with open(os.path.join(path, file_name + extension), encoding="utf-8") as file:
            objects = json.load(file)
            entities = []
            for obj in objects:
                seq = [obj[name] for name in entity_type.field_names()]
                entities.append(entity_type.from_sequence(seq))
            return entities

    @staticmethod
    def write(entities: list[Entity],
              path: str,
              file_name: str = None,
              extension: str = ".json",
              pretty: bool = True) -> None:
        if file_name is None:
            file_name = entities[0].collection_name()

        with open(os.path.join(path, file_name + extension), "w", encoding="utf-8") as file:
            json.dump([entity.__dict__ for entity in entities], file,
                      indent=2 if pretty else None, ensure_ascii=False)