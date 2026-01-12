from models import Person, Application, VaultRequest
from sqlalchemy.dialects import mysql

def get_all_reports(db, managers_id):
    # Recursively find all people reporting to a manager
    reports = []
    stack = [managers_id]

    while stack:
        current = stack.pop()
        people = db.query(Person).filter(Person.managers_id == current).all()
        for p in people:
            reports.append(p.corporate_key)
            stack.append(p.corporate_key)

    return reports

def get_visible_servers(db, corporate_key):
    # Is IT Custodian?    
    # apps = db.query(Application).filter(
    #     Application.it_custodian_ck == corporate_key)
    
    # # Debugging - print the raw query
    # print(str(apps.statement.compile(dialect=mysql.dialect(), compile_kwargs={"literal_binds": True})))  
    # all_apps = apps.all()
    
    apps = db.query(Application).filter(
        Application.it_custodian_ck == corporate_key
    ).all()
    if apps:
        return [a.server_name for a in apps]
    

    # Is Manager?
    reports = get_all_reports(db, corporate_key)
    apps = db.query(Application).filter(
        Application.it_custodian_ck.in_(reports)
    ).all()
    return [a.server_name for a in apps]