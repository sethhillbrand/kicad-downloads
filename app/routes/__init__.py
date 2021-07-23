from starlette.routing import Mount, Route, Router

from .api import api_routes
from .kicad import kicad_routes

async def repojson(request):
    return PlainTextResponse("Homepage")
    
async def packagesjson(request):
    return PlainTextResponse("Homepage")

# mounted app can also be an instance of `Router()`
routes = Router([
    Route("/repository.json", endpoint=repojson),
    Route("/packages.json", endpoint=packagesjson),
    Mount('/api', app=api_routes),
    Mount('/kicad', app=kicad_routes),
])