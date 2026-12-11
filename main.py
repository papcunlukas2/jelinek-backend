from fastapi import FastAPI, HTTPException  # > uv run fastapi dev
from datetime import datetime

app = FastAPI()

MENU = [
    {"id": 1, "nazov": "Sendvic", "kategoria": "jedlo", "cena": 2.5},
    {"id": 2, "nazov": "Jablkovy muffin", "kategoria": "jedlo", "cena": 1.2},
    {"id": 3, "nazov": "Muffin", "kategoria": "jedlo", "cena": 1.8},
    {"id": 4, "nazov": "Croissant", "kategoria": "jedlo", "cena": 1.5},
]


@app.get("/")
def uvod():
    return {"sprava": "Skolsky bufet"}


@app.get("/menu")
def vypis_menu():
    return MENU


@app.get("/menu/{id_jedla}")
def vypis_jedlo(id_jedla: int):
    try:
        return {"jedlo": MENU[id_jedla - 1].get("nazov")}
    except IndexError:
        raise HTTPException(status_code=404, detail="Polozka sa nenasla.")


@app.get("/info")
def info():
    return {"nazov": "Skolsky bufet", "poschodie": 1}


# pridjte endpoit /datum, ktory vrati dnesny datum
# otvorte vsetky endpointy v prehliadaci a sko trolujte, ze funguje


@app.get("/datum")
def datum():
    return {"dnesny_datum": datetime.today().strftime("%d.%m.%Y")}
