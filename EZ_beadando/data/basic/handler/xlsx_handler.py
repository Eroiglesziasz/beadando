from typing import Type
import openpyxl
from data.basic.model import Entity


class XLSXHandler:
    @staticmethod
    def write(entities: list[Entity],
              workbook: openpyxl.Workbook,
              sheet_name: str = None,
              heading: bool = True) -> None:
        if sheet_name is None:
            sheet_name = entities[0].collection_name()

        if sheet_name in workbook.sheetnames:
            del workbook[sheet_name]
        sheet = workbook.create_sheet(sheet_name)

        field_names = entities[0].field_names()
        if heading:
            for col in range(len(field_names)):
                sheet.cell(row=1, column=col + 1, value=field_names[col])

        offset = 2 if heading else 1
        for row in range(len(entities)):
            values = entities[row].to_sequence()
            for col in range(len(values)):
                sheet.cell(row=row + offset, column=col + 1, value=values[col])

    @staticmethod
    def read(entity_type: Type[Entity],
             workbook: openpyxl.Workbook,
             sheet_name: str = None,
             heading: bool = True) -> list[Entity]:
        if sheet_name is None:
            sheet_name = entity_type.collection_name()

        sheet = workbook[sheet_name]
        entities = []
        col_count = len(entity_type.field_names())

        row = 2 if heading else 1
        while True:
            if sheet.cell(row=row, column=1).value is None:
                break
            seq = [sheet.cell(row=row, column=col + 1).value for col in range(col_count)]
            entities.append(entity_type.from_sequence(seq))
            row += 1

        return entities