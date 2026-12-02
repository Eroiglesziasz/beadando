import random
from faker import Faker
from data.basic.model import Person, Membership, WorkoutLog


def generate_people(n: int,
                    male_ratio: float = 0.5,
                    locale: str = "hu_HU",
                    unique: bool = False,
                    min_age: int = 16,
                    max_age: int = 70) -> list[Person]:
    assert n > 0
    assert 0 <= male_ratio <= 1
    assert min_age >= 0
    assert min_age <= max_age <= 100

    people = []
    fake = Faker(locale)
    fake = fake if not unique else fake.unique

    for i in range(n):
        male = random.random() < male_ratio
        person = Person(
            f"P-{str(i + 1).zfill(6)}",
            fake.name_male() if male else fake.name_female(),
            random.randint(min_age, max_age),
            male
        )
        people.append(person)

    return people


def generate_memberships(n: int,
                         people: list[Person],
                         active_ratio: float = 0.7,
                         min_price: int = 12000,
                         max_price: int = 120000) -> list[Membership]:
    assert n > 0
    assert len(people) > 0
    assert 0 <= active_ratio <= 1
    assert 0 <= min_price <= max_price

    plans = ["Havi", "Negyedéves", "Éves", "Diák havi", "10 alkalmas"]
    memberships = []

    for i in range(n):
        owner = random.choice(people)
        active = random.random() < active_ratio
        membership = Membership(
            f"M-{str(i + 1).zfill(6)}",
            owner.id,
            random.choice(plans),
            random.randrange(min_price, max_price + 1, 500),
            active
        )
        memberships.append(membership)

    return memberships


def generate_workout_logs(n: int,
                          people: list[Person],
                          min_duration: int = 30,
                          max_duration: int = 120) -> list[WorkoutLog]:
    assert n > 0
    assert len(people) > 0
    assert 0 < min_duration <= max_duration

    muscle_groups = ["Push", "Pull", "Legs", "Upper", "Lower", "Cardio"]
    fake = Faker()
    logs = []

    for i in range(n):
        member = random.choice(people)
        log = WorkoutLog(
            f"L-{str(i + 1).zfill(6)}",
            member.id,
            str(fake.date_between(start_date="-90d", end_date="today")),
            random.choice(muscle_groups),
            random.randint(min_duration, max_duration)
        )
        logs.append(log)

    return logs


def generate_dataset(n: int) -> tuple[list[Person], list[Membership], list[WorkoutLog]]:
    people = generate_people(n)
    memberships = generate_memberships(n * 2, people)
    logs = generate_workout_logs(n * 4, people)
    return people, memberships, logs