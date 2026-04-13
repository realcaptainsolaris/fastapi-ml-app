# FastAPI ML API (Article Series)

This repository contains the code for a three-part article series on serving machine learning models with FastAPI. The goal is to move from a simple model API to a more realistic, production-oriented system step by step.

Each stage of the project is versioned using Git tags, allowing you to follow along with the exact state of the code for each article.

---

## Version Overview

- `v0.1` → Basic FastAPI model serving with Docker  
- `v0.2` → PostgreSQL integration and prediction persistence  
- `v0.3` → Async API, scalable architecture

---
## Project Overview

The project demonstrates how to:

- train and persist a machine learning model  
- expose it via a FastAPI service  
- store predictions in a database  
- run everything in a reproducible Docker setup  

The focus is not on complex models, but on clean structure and real-world practices.

---

## Async Architecture
The API now uses async database access while keeping model inference synchronous.



## Project Structure

```text
fastapi-ml-api/
│
├── app/
│   ├── main.py        # FastAPI entrypoint
│   ├── model.py       # model loading
│   ├── schema.py      # request/response schemas
│   ├── db.py          # database setup
│   ├── models.py      # ORM models
│   └── crud.py        # database operations
│
├── ml/
│   └── train.py       # model training script
│
├── model/
│   └── model.joblib   # serialized model
│
├── pyproject.toml
├── uv.lock
├── Dockerfile
└── docker-compose.yml
````

---

## Getting Started

Clone the repository:

```bash
git clone https://github.com/realcaptainsolaris/fastapi-ml-app
cd fastapi-ml-app
```

Check out a specific article version:

```bash
git checkout v0.3
```

---

## Training the Model

Before starting the API, train and persist the model:

```bash
uv run ml/train.py
```

This will create:

```text
model/model.joblib
```

---

## Running the Application

Start the full setup (API + PostgreSQL):

```bash
docker compose up --build
```

The API will be available at:

```text
http://localhost:8000
```

---

## Testing the API

Send a prediction request:

```bash
curl -X POST "http://localhost:8000/predict" \
     -H "Content-Type: application/json" \
     -d '{"data": [5.1, 3.5, 1.4, 0.2]}'
```

Example response:

```json
{
  "class_id": 0,
  "class_name": "setosa",
  "probabilities": [0.98, 0.01, 0.01]
}
```

---

## Inspecting Stored Predictions

Connect to the PostgreSQL container:

```bash
docker exec -it fastapi-ml-app-db-1 psql -U postgres -d app
```

Query stored predictions:

```sql
SELECT * FROM predictions;
```

---

## Notes

This repository evolves over multiple articles. The `main` branch always reflects the latest state, while Git tags provide stable snapshots for each stage.

The project is intentionally minimal but structured in a way that mirrors real-world applications, making it a solid foundation for further extensions.

