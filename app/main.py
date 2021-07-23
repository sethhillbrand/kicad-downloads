from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.routes import routes
import app.config as config

app = FastAPI()
app.debug = config.DEBUG

templates = Jinja2Templates(directory='templates')
app.mount('/static', StaticFiles(directory='statics'), name='static')


app.mount('/', routes)