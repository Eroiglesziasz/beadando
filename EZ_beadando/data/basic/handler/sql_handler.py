from typing import Type
import oracledb
from oracledb import Connection, DatabaseError
from data.basic.model import Entity, Person, Membership, WorkoutLog


class OracleHandler:
    @staticmethod
    def drop_tables(connection: Connection) -> None:
        cursor = connection.cursor()
        for table in ["workout_logs", "memberships", "people"]:
            try:
                cursor.execute(f"DROP TABLE {table} PURGE")
            except DatabaseError:
                pass
        cursor.close()

    @staticmethod
    def create_tables(connection: Connection) -> None:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE people (
                id VARCHAR2(10) PRIMARY KEY,
                name VARCHAR2(100),
                age NUMBER(5),
                male NUMBER(1)
            )
        """)

        cursor.execute("""
            CREATE TABLE memberships (
                membership_id VARCHAR2(10) PRIMARY KEY,
                person_id VARCHAR2(10) NOT NULL,
                plan_type VARCHAR2(30),
                price NUMBER(10),
                active NUMBER(1),
                CONSTRAINT fk_membership_person FOREIGN KEY (person_id) REFERENCES people(id)
            )
        """)

        cursor.execute("""
            CREATE TABLE workout_logs (
                log_id VARCHAR2(10) PRIMARY KEY,
                person_id VARCHAR2(10) NOT NULL,
                workout_date VARCHAR2(20),
                muscle_group VARCHAR2(30),
                duration_min NUMBER(5),
                CONSTRAINT fk_workout_person FOREIGN KEY (person_id) REFERENCES people(id)
            )
        """)

        connection.commit()
        cursor.close()

    @staticmethod
    def write(entities: list[Entity], connection: Connection) -> None:
        cursor = connection.cursor()

        if isinstance(entities[0], Person):
            cursor.executemany(
                "INSERT INTO people (id, name, age, male) VALUES (:1, :2, :3, :4)",
                [(p.id, p.name, p.age, int(p.male)) for p in entities]
            )
        elif isinstance(entities[0], Membership):
            cursor.executemany(
                "INSERT INTO memberships (membership_id, person_id, plan_type, price, active) VALUES (:1, :2, :3, :4, :5)",
                [(m.membership_id, m.person_id, m.plan_type, m.price, int(m.active)) for m in entities]
            )
        elif isinstance(entities[0], WorkoutLog):
            cursor.executemany(
                "INSERT INTO workout_logs (log_id, person_id, workout_date, muscle_group, duration_min) VALUES (:1, :2, :3, :4, :5)",
                [(w.log_id, w.person_id, w.workout_date, w.muscle_group, w.duration_min) for w in entities]
            )
        else:
            raise RuntimeError("Ismeretlen entitás típus")

        connection.commit()
        cursor.close()

    @staticmethod
    def read(entity_type: Type[Entity], connection: Connection) -> list[Entity]:
        cursor = connection.cursor()
        cursor.execute(f"SELECT * FROM {entity_type.collection_name()}")
        rows = cursor.fetchall()
        cursor.close()

        if entity_type == Person:
            return [Person(r[0], r[1], int(r[2]), bool(r[3])) for r in rows]
        elif entity_type == Membership:
            return [Membership(r[0], r[1], r[2], int(r[3]), bool(r[4])) for r in rows]
        elif entity_type == WorkoutLog:
            return [WorkoutLog(r[0], r[1], r[2], r[3], int(r[4])) for r in rows]
        else:
            raise RuntimeError("Ismeretlen entitás típus")