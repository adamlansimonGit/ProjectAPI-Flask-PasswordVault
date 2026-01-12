from models import Person, Application, VaultRequest
from database import SessionLocal

def load_data(hierarchy, applications, requests):
    db = SessionLocal()

    # Load hierarchy
    for row in hierarchy:
        db.add(Person(
            user=row["user"],
            uid=row["uid"],
            managers_id=row["managers_id"]
        ))

    # Load applications
    for row in applications:
        db.add(Application(
            app_name=row["app_name"],
            server_name=row["server_name"],
            it_custodian_ck=row["it_custodian_ck"]
        ))

    # Load vault requests
    for row in requests:
        db.add(VaultRequest(
            user_ck=row["uid"],
            server_name=row["server_name"],
            reason=row["reason"],
            request_number=row["request_number"]
        ))

    db.commit()
    db.close()