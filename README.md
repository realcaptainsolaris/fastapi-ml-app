# FastAPI ML API (Article Series)

This repository contains the code for a three-part article series on serving machine learning models with FastAPI. The focus is on building a clean, reproducible setup that separates model training from inference and runs consistently using Docker.

The project demonstrates how a simple scikit-learn model can be exposed as an HTTP API and consumed by other systems. While the model itself is intentionally simple, the surrounding structure reflects real-world practices.

---

## Project Overview

The repository is organized into three main parts:

- `ml/` contains the training logic  
- `model/` stores the serialized model artifact  
- `app/` contains the FastAPI application  

This separation ensures that training happens offline, while the API only handles inference.

---

## Project Structure

```text
fastapi-ml-api/
│
├── app/
│   ├── main.py
│   ├── model.py
│   └── schema.py
│
├── ml/
│   └── train.py
│
├── model/
│   └── model.joblib
│
├── pyproject.toml
├── uv.lock
├── Dockerfile
└── docker-compose.yml
````

---

## Setup

Initialize the project with uv and install dependencies:

```bash
uv sync
```

---

## Training the Model

Before starting the API, the model must be trained and saved:

```bash
uv run ml/train.py
```

This will create the file:

```text
model/model.joblib
```

---

## Running the API

Start the application using Docker Compose:

```bash
docker compose up -d --build
```

The API will be available at:

```text
http://localhost:8000
```

---

## Testing the API

You can use curl to send a prediction request:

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

## Versioning

Each article in the series corresponds to a Git tag.

To check out the code for the first article:

```bash
git checkout v0.1
```

---

## Notes

This project intentionally keeps the model simple and focuses on structure, reproducibility, and deployment. Later articles extend this setup with persistence, logging, and scaling considerations.

