from fastapi import FastAPI  # > uv run fastapi dev

app = FastAPI()


@app.get("/")
async def root():
    return {
        "sprava": "Školský bufet"
    }  # namiesto Školský bufet moze byt Hello World a namiesto sprava moze byt message napr.


@app.get("/test")
async def test():
    return "Toto je testovaci endpoint."


@app.get("/menu")
async def menu():
    items: list = [{"id": 1, "name": "hotdog"}, {"id": 2, "name": "Pizaa"}]

    return items
