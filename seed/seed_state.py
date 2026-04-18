from modules.state import State  # adjust import based on your project


def seed_katsina_state(db_session):
    """
    Insert Katsina State LGAs if they do not exist
    """

    states = [
        {"name": "katsina", "id": "e24c087d-63b3-47c7-a0c8-b6869963db2d"}
    ]

    for s in states:
        exists = db_session.query(State).filter(
            State.id == s["id"]
        ).first()

        if not exists:
            db_session.add(State(name=s["name"], id=s["id"]))

    db_session.commit()