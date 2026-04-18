from modules.user import Role  # adjust import based on your project structure


def seed_roles(db_session):
    """
    Insert default roles if they do not exist
    """

    roles = [
        {"role_name": "staff", "role": 1, "description": None},
        {"role_name": "admin", "role": 0, "description": None},
    ]

    for r in roles:
        exists = db_session.query(Role).filter(
            (Role.role == r["role"]) | (Role.role_name == r["role_name"])
        ).first()

        if not exists:
            db_session.add(Role(**r))

    db_session.commit()