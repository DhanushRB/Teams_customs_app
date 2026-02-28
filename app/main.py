from fastapi import FastAPI, Request, Response
from botbuilder.core import (
    BotFrameworkAdapter,
    BotFrameworkAdapterSettings,
    TurnContext,
)
from botbuilder.schema import Activity

from app.bot import MentionCallBot
from app.config import DefaultConfig
import logging
import asyncio

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()
CONFIG = DefaultConfig()

@app.middleware("http")
async def log_requests(request: Request, call_next):
    logger.info(f"Incoming request: {request.method} {request.url.path}")
    response = await call_next(request)
    logger.info(f"Response status: {response.status_code}")
    return response

# Create adapter
SETTINGS = BotFrameworkAdapterSettings(CONFIG.APP_ID, CONFIG.APP_PASSWORD)
ADAPTER = BotFrameworkAdapter(SETTINGS)

# Create Bot
BOT = MentionCallBot()

@app.post("/api/messages")
async def messages(request: Request):
    """
    Main webhook endpoint for Bot Framework to POST messages.
    """
    try:
        if "application/json" in request.headers.get("content-type", ""):
            body = await request.json()
        else:
            logger.warning("Returning 415: Unsupported Media Type")
            return Response(status_code=415)

        activity = Activity().deserialize(body)
        auth_header = request.headers.get("Authorization", "")

        # Added logging for debugging
        logger.info(f"Received activity: {activity.type}")

        async def aux_func(turn_context: TurnContext):
            await BOT.on_turn(turn_context)

        response = await ADAPTER.process_activity(activity, auth_header, aux_func)
        if response:
            return Response(content=response.body, status_code=response.status)
        return Response(status_code=201)
    except Exception as e:
        logger.error(f"EXCEPTION in /api/messages: {e}", exc_info=True)
        return Response(content=str(e), status_code=400) # Temporary 400 to see error in Emulator

@app.get("/")
async def root():
    return {"status": "ok", "message": "Teams Mention-Call Bot is running!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=CONFIG.PORT)
