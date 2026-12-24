"""FastAPI-приложение: счётчик посещений через Redis.

Задание 3: вся логика Redis вынесена в services/redis_service.py,
отсюда мы только импортируем её функции.
"""
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from services.redis_service import get_visits, increment_visits, ping

app = FastAPI(title="Счётчик посещений на Redis")
templates = Jinja2Templates(directory="templates")


@app.on_event("startup")
def check_redis() -> None:
    """При старте сразу видно, жив ли Redis, — иначе искать проблему проще."""
    if not ping():
        print("[!] Redis недоступен: запустите его и перезапустите приложение")


@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    """Главная страница: увеличивает счётчик и показывает его число.

    Заход инкрементирует счётчик (INCR) и тут же отдает значение
    на фронтенд — на странице всегда видно текущее число посещений.
    """
    visits = increment_visits()
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"visits": visits},
    )


@app.get("/api/visits")
def visits_api():
    """Задание 2 (API-вариант): только читаем ключ, счётчик не трогаем.

    Удобно проверить GET-запросом или через redis-cli: GET visits.
    """
    return {"visits": get_visits()}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
