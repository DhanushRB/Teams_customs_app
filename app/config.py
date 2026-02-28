import os
from dotenv import load_dotenv

load_dotenv()

class DefaultConfig:
    """ Bot Configuration """
    PORT = 3978
    APP_ID = os.environ.get("Microsoft_App_Id", "")
    APP_PASSWORD = os.environ.get("Microsoft_App_Password", "")
