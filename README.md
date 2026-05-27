# cars-get-form


Simple FastAPI app to add and search cars (in-memory storage).

Run:

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Routes:
- `GET /cars` - list all cars
- `GET /cars/search?car_name=...` - search by name (starts with or contains)
- `GET /cars/new` - form to add car
- `POST /cars/new` - submit new car, then redirected to `/cars`

Notes:
- Storage is in-memory; restarting the server resets the list.
