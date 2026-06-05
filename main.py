from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

# Load CSV
df = pd.read_csv("q-fastapi (2).csv")

@app.get("/")
async def root():
    return {"message": "API Running"}

@app.get("/api")
async def get_students(
    class_: list[str] | None = Query(None, alias="class")
):
    filtered_df = df

    if class_:
        filtered_df = df[df["class"].isin(class_)]

    return {
        "students": filtered_df.to_dict(orient="records")
    }