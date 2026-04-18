from modules.state import LGA  # adjust import based on your project


def seed_katsina_lgas(db_session):
    """
    Insert Katsina State LGAs if they do not exist
    """

    state_id = "e24c087d-63b3-47c7-a0c8-b6869963db2d"

    lgas = [
        "Bakori", "Batagarawa", "Batsari", "Baure", "Bindawa", "Charanchi",
        "Dandume", "Danja", "Dan Musa", "Daura", "Dutsi", "Dutsin-Ma",
        "Faskari", "Funtua", "Ingawa", "Jibia", "Kafur", "Kaita", "Kankara",
        "Kankia", "Katsina", "Kurfi", "Kusada", "Mai'Adua", "Malumfashi",
        "Mani", "Mashi", "Matazu", "Musawa", "Rimi", "Sabuwa", "Safana",
        "Sandamu", "Zango"
    ]

    for lga_name in lgas:
        exists = db_session.query(LGA).filter(
            (LGA.name == lga_name) & (LGA.state_id == state_id)
        ).first()

        if not exists:
            db_session.add(LGA(
                name=lga_name,
                state_id=state_id
            ))

    db_session.commit()