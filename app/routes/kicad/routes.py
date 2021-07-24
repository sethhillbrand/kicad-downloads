from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse, \
    PlainTextResponse, \
    RedirectResponse, \
    StreamingResponse, \
    FileResponse, \
    HTMLResponse, \
    Response
    
from fastapi.requests import Request

from operator import itemgetter

from app.models import *
from app.resources import templates
import app.data
import app.s3

application = FastAPI()

@application.route('/')
async def index(request):
    content = []
    return JSONResponse(content)

    
@application.route('/{platform}')
async def get_platform_page(request: Request) -> Response:
    content = []
    return JSONResponse(content)
    

@application.route('/{platform}/explorer/{train}')
async def get_explorer_view(request: Request) -> Response:
    platform = request.path_params['platform']
    train = request.path_params['train']

    if platform not in app.data.platforms:
        raise HTTPException(status_code=404, detail="Unknown platform")

    platform_config = app.data.platforms[platform]
    
    if train not in platform_config['explorer']:
        raise HTTPException(status_code=404, detail="Unknown train")

    train_data = platform_config['explorer'][ train ]

    files = app.s3.fetch_s3_objects(train_data['prefix'])

    files = files.values()
    files = sorted(files, key=itemgetter('last_modified'), reverse=True)

    return templates.TemplateResponse("files/explorer.html", 
                                                    {
                                                        "request": request,
                                                        "platform": platform_config, 
                                                        "train": train_data,
                                                        "files": files
                                                    })