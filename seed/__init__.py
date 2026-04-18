
from .seed_role import seed_roles
from .seed_lga import seed_katsina_lgas
from .seed_state import seed_katsina_state
from .seed_admin import seed_admin
# from .seed_plans import seed_plans


def run_seeders(db_session):
    """
    Run all database seeders
    """

    seed_roles(db_session)
    seed_katsina_state(db_session)
    seed_katsina_lgas(db_session)
    # seed_admin(db_session)


    # seed_plans(db_session)