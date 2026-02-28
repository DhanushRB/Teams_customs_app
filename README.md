# Microsoft Teams Mention-Call Bot (Python + FastAPI)

This bot detects when it is mentioned alongside the keyword "call" and generates a Microsoft Teams deep call link for the mentioned user.

## 🎯 Scenario
User types: `@BotName @User call me`  
Bot responds with a Hero Card: `📞 Calling User...` and a **[Start Call]** button.

## 🏗 Project Structure
- `app/bot.py`: Core logic for mention detection and card generation.
- `app/main.py`: FastAPI server and Bot Framework Adapter setup.
- `app/config.py`: Environment variable management.
- `requirements.txt`: Python dependencies.

## � Testing Locally WITHOUT Azure (Bot Framework Emulator)

If you don't have a `MicrosoftAppId` or Azure account, you can use the **Bot Framework Emulator**.

### 1. Download the Emulator
Download and install the **Bot Framework Emulator (V4)** from the [GitHub releases page](https://github.com/Microsoft/BotFramework-Emulator/releases).

### 2. Prepare the Bot
1. Leave `MicrosoftAppId` and `MicrosoftAppPassword` empty in your `.env` file.
2. Start your bot:
   ```bash
   uvicorn app.main:app --reload --port 3978
   ```

### 3. Connect via Emulator
1. Open the Bot Framework Emulator.
2. Click **"Open Bot"**.
3. Enter the Bot URL: `http://localhost:3978/api/messages`.
4. Keep **Microsoft App ID** and **Microsoft App Password** blank.
5. Click **Connect**.

### 4. Test the Logic
Type a message like:
`@AnyUser call me`

The Emulator will show the Hero Card response with the "Start Call" button.

---

## �🚀 Local Development Setup (For Teams Integration)
*Note: This requires an Azure Bot Registration.*

### 1. Create and Activate Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 2. Install Dependencies
```bash
python -m pip install -r requirements.txt
```

### 3. Configure Environment
Create a `.env` file in the root directory based on `.env.example`:
```
MicrosoftAppId=YOUR_MICROSOFT_APP_ID
MicrosoftAppPassword=YOUR_MICROSOFT_APP_PASSWORD
```

### 4. Run the Bot
```bash
uvicorn app.main:app --reload --port 3978
```

### 5. Expose Local Tunnel
Use ngrok to expose your local port:
```bash
ngrok http 3978
```
Copy the Forwarding URL (e.g., `https://xxxx.ngrok.io`).

### 6. Bot Channel Registration
1. Go to [Azure Portal](https://portal.azure.com).
2. Create/Update a **Bot Channels Registration**.
3. Set the **Messaging Endpoint** to `https://xxxx.ngrok.io/api/messages`.
4. Add the **Microsoft Teams** channel.

## ☁️ Deployment to Azure

### 1. Create Azure App Service
1. Create a "Web App" in Azure (Linux with Python 3.10+).
2. In **Configuration**, add the environment variables:
   - `MicrosoftAppId`
   - `MicrosoftAppPassword`

### 2. Deploy Code
- Deploy via Git, VS Code, or Azure CLI.
- Ensure the start command is: `gunicorn -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000 app.main:app` (or similar for Azure).

### 3. Update Messaging Endpoint
- Go to your Bot Channels Registration in Azure.
- Update the messaging endpoint to: `https://your-app-service-name.azurewebsites.net/api/messages`.

## 🧪 Testing in Teams
1. Install the bot in a Team or Chat.
2. Mention the bot and a user with the word "call":
   - `@BotName @Dhanush call me`
3. Click the **Start Call** button in the bot's response.
