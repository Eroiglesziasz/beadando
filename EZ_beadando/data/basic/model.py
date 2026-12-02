from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from functools import total_ordering


class Entity(ABC):
    @staticmethod
    @abstractmethod
    def collection_name() -> str:
        pass

    @staticmethod
    @abstractmethod
    def field_names() -> list[str]:
        pass

    @staticmethod
    @abstractmethod
    def from_sequence(seq: list[str]) -> "Entity":
        pass

    @abstractmethod
    def to_sequence(self) -> list[str]:
        pass


@dataclass(unsafe_hash=True)
@total_ordering
class Person(Entity):
    id: str = field(hash=True)
    name: str = field(compare=False)
    age: int = field(compare=False)
    male: bool = field(compare=False, default=True)

    def __lt__(self, o: object) -> bool:
        if not isinstance(o, Person):
            return NotImplemented
        return self.id < o.id

    @staticmethod
    def collection_name() -> str:
        return "people"

    @staticmethod
    def field_names() -> list[str]:
        return ["id", "name", "age", "male"]

    @staticmethod
    def from_sequence(seq: list[str]) -> "Person":
        return Person(seq[0], seq[1], int(seq[2]), seq[3] == "True" if isinstance(seq[3], str) else bool(seq[3]))

    def to_sequence(self) -> list[str]:
        return [self.id, self.name, str(self.age), str(self.male)]


@dataclass(unsafe_hash=True)
@total_ordering
class Membership(Entity):
    membership_id: str = field(hash=True)
    person_id: str = field(compare=False)
    plan_type: str = field(compare=False)
    price: int = field(compare=False)
    active: bool = field(compare=False, default=True)

    def __lt__(self, o: object) -> bool:
        if not isinstance(o, Membership):
            return NotImplemented
        return self.membership_id < o.membership_id

    @staticmethod
    def collection_name() -> str:
        return "memberships"

    @staticmethod
    def field_names() -> list[str]:
        return ["membership_id", "person_id", "plan_type", "price", "active"]

    @staticmethod
    def from_sequence(seq: list[str]) -> "Membership":
        return Membership(
            seq[0],
            seq[1],
            seq[2],
            int(seq[3]),
            seq[4] == "True" if isinstance(seq[4], str) else bool(seq[4])
        )

    def to_sequence(self) -> list[str]:
        return [self.membership_id, self.person_id, self.plan_type, str(self.price), str(self.active)]


@dataclass(unsafe_hash=True)
@total_ordering
class WorkoutLog(Entity):
    log_id: str = field(hash=True)
    person_id: str = field(compare=False)
    workout_date: str = field(compare=False)
    muscle_group: str = field(compare=False)
    duration_min: int = field(compare=False)

    def __lt__(self, o: object) -> bool:
        if not isinstance(o, WorkoutLog):
            return NotImplemented
        return self.log_id < o.log_id

    @staticmethod
    def collection_name() -> str:
        return "workout_logs"

    @staticmethod
    def field_names() -> list[str]:
        return ["log_id", "person_id", "workout_date", "muscle_group", "duration_min"]

    @staticmethod
    def from_sequence(seq: list[str]) -> "WorkoutLog":
        return WorkoutLog(seq[0], seq[1], seq[2], seq[3], int(seq[4]))

    def to_sequence(self) -> list[str]:
        return [self.log_id, self.person_id, self.workout_date, self.muscle_group, str(self.duration_min)] 