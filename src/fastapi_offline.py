from fastapi import FastAPI
import app_db as db

class FastAPIoffline(FastAPI):
    def get_movies():
        return db.select_all_records()