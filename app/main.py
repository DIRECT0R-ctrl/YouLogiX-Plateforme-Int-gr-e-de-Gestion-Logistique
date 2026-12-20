import logging

from fastapi import FastAPI

from app.core.config import get_settings
from app.core.exceptions import (
    YouLogiXException,
    youlogix_exception_handler,
)
from app.modules.chatbot.router import router as chatbot_router
from app.modules.clients.router import router as clients_router
from app.modules.colis.router import router as colis_router
from app.modules.destinataires.router import router as destinataires_router
from app.modules.livreur.router import router as livreurs_router
from app.modules.zones.router import router as zones_router


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    debug=settings.debug,
    version="1.0.0",
)
app.add_exception_handler(YouLogiXException, youlogix_exception_handler)
app.include_router(clients_router)
app.include_router(colis_router)
app.include_router(destinataires_router)
app.include_router(livreurs_router)
app.include_router(zones_router)
app.include_router(chatbot_router)


@app.get(
    "/",
    tags=["Health"],
    summary="Check API health",
    description="Verify that the YouLogiX API is running",
)
def health_check() -> dict[str, str]:
    return {
        "message": "Welcome to YouLogiX API",
        "status": "running",
    }
