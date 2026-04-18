
from modules.state import LGA
from modules.user import User  # adjust import based on your project


def seed_admin(db_session):
    """
    Insert Katsina State LGAs if they do not exist
    """

    lga_id = db_session.query(LGA).filter_by(name="katsina").first()
    admin = {
        "business_id": None,
        "branch_id": None,
        "role": 0,
        "name": "Admin Admin",
        "email": "staff08000000000@amfat.com",
        "phone": "08000000000",
        "password": "123456",
        "lga_id": lga_id.id,
        "is_active": 1,
        "is_staff": 1
    }


    exists = db_session.query(User).filter().first()

    if not exists:
        new_user = User(**admin)
        db_session.add(new_user)
        db_session.commit()