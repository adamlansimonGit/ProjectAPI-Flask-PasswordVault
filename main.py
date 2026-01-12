from fastapi import FastAPI
import csv, os
from database import init_db, SessionLocal, engine
from loader import load_data
from access import get_visible_servers
from models import VaultRequest
from ast import List
from pydantic import BaseModel
from typing import List
import pandas as pd
import sqlite3

# Initialize FastAPI app
app = FastAPI()
# Initialize the database
init_db()

# Define API endpoints
@app.get("/")
def root():
    return {"message": "API is running"}

# Endpoint to process and load data from CSV files into the database
@app.post("/process-data")
def process_data():
    # Define paths to CSV files
    CSV_FILES = {
        "persons": r"D:\Assignment\Project\data\persons.csv",
        "applications": r"D:\Assignment\Project\data\application.csv",
        "vault_requests": r"D:\Assignment\Project\data\vault_requests.csv"
    }

    # Load each CSV into the corresponding table
    for table, csv_path in CSV_FILES.items():
        # Load data into the database, replacing existing tables
        df = pd.read_csv(csv_path)
        # to_sql with if_exists="replace" to overwrite existing tables
        df.to_sql(table, engine, if_exists="replace", index=False)
        print(f"✅ Loaded table '{table}'")
    
    return {"status": "data processed"}

# Endpoint to export vault requests for visible servers based on corporate key
@app.get("/export/{corporate_key}")
def export_data(corporate_key: str):
    
    # open a database session
    db = SessionLocal()
    servers = get_visible_servers(db, corporate_key)
    
    print(servers)

    # query vault_requests for servers
    records = db.query(VaultRequest)\
        .filter(VaultRequest.server_name.in_(servers))\
        .all()
        
    print(records)

    # create output directory if not exists
    os.makedirs("output", exist_ok=True)
    path = f"output/{corporate_key}.csv"

    # export to csv
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["uid", "server", "reason", "request_number"])
        for r in records:
            writer.writerow([r.uid, r.server_name, r.reason, r.request_number])

    return {"file": path}

# Endpoint to check if vault_requests table is empty
@app.get("/db-status")
def db_status():
    db = SessionLocal()
    #check if vault_requests table is empty
    count = db.query(VaultRequest).count()
    return {"empty": count == 0}