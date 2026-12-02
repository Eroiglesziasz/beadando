import os
import openpyxl

from data.basic.generator import generate_dataset
from data.basic.model import Person, Membership, WorkoutLog
from data.basic.handler.csv_handler import CSVHandler
from data.basic.handler.json_handler import JSONHandler
from data.basic.handler.xlsx_handler import XLSXHandler


if __name__ == "__main__":
    output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)

    people, memberships, logs = generate_dataset(10)

    CSVHandler.write(people, output_dir)
    CSVHandler.write(memberships, output_dir)
    CSVHandler.write(logs, output_dir)

    read_people = CSVHandler.read(Person, output_dir)
    print(f"CSV-ből visszaolvasva: {len(read_people)} fő | Példa: {read_people[0]}")

    JSONHandler.write(people, output_dir)
    JSONHandler.write(memberships, output_dir)
    JSONHandler.write(logs, output_dir)

    read_memberships = JSONHandler.read(Membership, output_dir)
    print(f"JSON-ből visszaolvasva: {len(read_memberships)} bérlet | Példa: {read_memberships[0]}")

    wb = openpyxl.Workbook()
    wb.remove(wb.active)

    XLSXHandler.write(people, wb)
    XLSXHandler.write(memberships, wb)
    XLSXHandler.write(logs, wb)

    xlsx_path = os.path.join(output_dir, "gym_data.xlsx")
    wb.save(xlsx_path)

    wb_read = openpyxl.load_workbook(xlsx_path)
    read_logs = XLSXHandler.read(WorkoutLog, wb_read)
    print(f"XLSX-ből visszaolvasva: {len(read_logs)} edzésnapló | Példa: {read_logs[0]}")