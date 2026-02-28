import logging
from botbuilder.core import ActivityHandler, TurnContext, CardFactory
from botbuilder.schema import Activity, ActivityTypes, HeroCard, CardAction, ActionTypes

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class MentionCallBot(ActivityHandler):
    """
    Teams Bot that detects mentions and the keyword 'call' to generate a deep link.
    """

    async def on_message_activity(self, turn_context: TurnContext):
        activity = turn_context.activity
        text = activity.text.lower() if activity.text else ""
        
        logger.info(f"Processing message: '{text}'")
        
        # 1. Extract mentions from entities (Standard Teams behavior)
        mentions_to_process = []
        if activity.entities:
            for entity in activity.entities:
                if entity.type == "mention":
                    mentioned = entity.get("mentioned", {})
                    mentions_to_process.append({
                        "name": mentioned.get("name", "User"),
                        "id": mentioned.get("email") or mentioned.get("id")
                    })

        # 2. Fallback for Emulator/Local testing (regex for @names)
        if not mentions_to_process and "@" in text:
            import re
            # Find words starting with @
            matches = re.findall(r"@(\w+)", text)
            for match in matches:
                mentions_to_process.append({
                    "name": match,
                    "id": f"{match}@example.com" # Mock email for testing
                })

        # Trigger logic
        if "call" in text and mentions_to_process:
            for user in mentions_to_process:
                user_name = user["name"]
                user_id = user["id"]

                if user_id:
                    logger.info(f"Generating call link for: {user_name} ({user_id})")
                    call_link = f"https://teams.microsoft.com/l/call/0/0?users={user_id}"
                    
                    card = HeroCard(
                        title="Start Call",
                        text=f"📞 Calling {user_name}...",
                        buttons=[
                            CardAction(
                                type=ActionTypes.open_url,
                                title="Start Call",
                                value=call_link
                            )
                        ]
                    )
                    
                    message = Activity(
                        type=ActivityTypes.message,
                        attachments=[CardFactory.hero_card(card)]
                    )
                    await turn_context.send_activity(message)
        else:
            logger.info("No 'call' keyword or no mentions detected.")
