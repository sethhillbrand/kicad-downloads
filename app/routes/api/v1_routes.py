from fastapi import FastAPI
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse, \
    Response

from app.models.api.v1 import *

import app.data as appdata
import semver

app = FastAPI()

@app.route('/')
async def index(request):
    content = []
    return JSONResponse(content)

@app.post('/update')
async def post_update(requestModel: UpdateGetRequestModel) -> Response:
    current_version = requestModel.current_version

    try:
        client_release = semver.Version.parse(current_version)
    except ValueError:
        return Response(status_code=404)
    
    client_release = semver.Version.parse(current_version)
    configured_release = semver.Version.parse(appdata.status['latest_update_release'])

    if configured_release <= client_release:
        return Response(status_code=204)

    if not appdata.status['latest_update_release'] in appdata.releases:
        return Response(status_code=500)
    
    release_info = appdata.releases[appdata.status['latest_update_release']]

    # check if the platform and arch have a configured download which indicates a update really is available
    downloadInfo = None
    for download in release_info['downloads']:
        if download['os'] == requestModel.platform and download['arch'] == requestModel.arch:
            downloadInfo = download
            break
    
    if downloadInfo == None:
        return Response(status_code=204)
    
    if requestModel.platform == 'windows':
        downloads_url = 'https://www.kicad.org/download/windows/'
    elif requestModel.platform == 'macos':
        downloads_url = 'https://www.kicad.org/download/macos/'
    else:
        downloads_url = 'https://www.kicad.org/download/linux/'

    responseObject = UpdateGetResponseModel(
        version=release_info['version'],
        release_date=release_info['release_date'],
        details_url=release_info['details_url'],
        downloads_url=downloads_url,
    )

    return JSONResponse(content=jsonable_encoder(responseObject))