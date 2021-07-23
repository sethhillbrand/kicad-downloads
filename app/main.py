from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.routes import routes
import app.config as config
import app.data

application = FastAPI()
application.debug = config.DEBUG

templates = Jinja2Templates(directory='templates')
application.mount('/static', StaticFiles(directory='static'), name='static')


application.mount('/', routes)


@application.on_event('startup')
async def startup():
    app.data.load_platforms()
    app.data.load_mirrors()

@application.exception_handler(404)
async def not_found(request, exc):
    context = {"request": request}
    return templates.TemplateResponse("404.html", context, status_code=404)


@application.exception_handler(500)
async def server_error(request, exc):
    context = {"request": request}
    return templates.TemplateResponse("500.html", context, status_code=500)