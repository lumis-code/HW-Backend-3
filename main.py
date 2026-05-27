from fastapi import FastAPI, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from pathlib import Path

BASE_DIR = Path(__file__).parent

app = FastAPI()
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

# In-memory car storage (no database)
_CARS = [
    {"id": 1, "name": "Mercedes C-Class", "year": 2020},
    {"id": 2, "name": "Mercedes A-Class", "year": 2019},
    {"id": 3, "name": "BMW 3 Series", "year": 2021},
    {"id": 4, "name": "BMW X5", "year": 2018},
    {"id": 5, "name": "Audi A4", "year": 2022},
    {"id": 6, "name": "Audi Q7", "year": 2017},
]

def _next_id():
    if not _CARS:
        return 1
    return max(c["id"] for c in _CARS) + 1


@app.get("/cars")
async def cars(request: Request):
    return templates.TemplateResponse("cars/list.html", {"request": request, "cars": list(reversed(_CARS))})


@app.get("/cars/search")
async def cars_search(request: Request, car_name: str = ""):
    q = (car_name or "").strip()
    cars = []
    if q:
        ql = q.lower()
        for c in _CARS:
            nl = c["name"].lower()
            if nl.startswith(ql) or ql in nl:
                cars.append(c)
        cars = list(reversed(cars))
    return templates.TemplateResponse("cars/search.html", {"request": request, "cars": cars, "query": q})


@app.get("/cars/new")
async def cars_new_get(request: Request):
    return templates.TemplateResponse("cars/new.html", {"request": request})


@app.post("/cars/new")
async def cars_new_post(request: Request, name: str = Form(...), year: str = Form("")):
    name = (name or "").strip()
    year = (year or "").strip()
    if not name:
        return templates.TemplateResponse("cars/new.html", {"request": request, "error": "Name is required", "name": name, "year": year})
    try:
        year_val = int(year) if year else None
    except ValueError:
        year_val = None
    new = {"id": _next_id(), "name": name, "year": year_val}
    _CARS.append(new)
    return RedirectResponse(url="/cars", status_code=303)
