from fastapi import FastAPI, HTTPException
import psycopg
import os
from dotenv import load_dotenv
load_dotenv()
db_user = os.environ["POSTGRES_USER"]
db_password = os.environ["POSTGRES_PASSWORD"]
db_name = os.environ["POSTGRES_DB"]



app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/seats/{seat_number}")
def get_seat(seat_number: int):
    with psycopg.connect(host="127.0.0.1", port=5432, user=db_user, password=db_password, dbname=db_name) as conn:
        row = conn.execute(
            "SELECT soldstatus FROM seats WHERE seat_number = %s", (seat_number,)
        ).fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail="Seat not found")
        return {"Seat Number": seat_number, "Sold Status": row[0]}