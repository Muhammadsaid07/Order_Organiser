# Order Forwarding Bot (Python)

A simple and professional Telegram bot for small businesses to handle orders.

## 🚀 Setup Instructions

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Environment**:
   Edit the `.env` file in the root directory:
   ```env
   BOT_TOKEN=your_telegram_bot_token
   ADMIN_ID=your_telegram_id
   ```
   - Get `BOT_TOKEN` from [@BotFather](https://t.me/BotFather).
   - Get `ADMIN_ID` from [@userinfobot](https://t.me/userinfobot).

3. **Run the Bot**:
   ```bash
   python main.py
   ```

## ☁️ PythonAnywhere Deployment

1. **Upload Files**: Upload all files to your PythonAnywhere account.
2. **Open Console**: Open a Bash console.
3. **Create Virtualenv**:
   ```bash
   mkvirtualenv --python=/usr/bin/python3.11 my-bot-env
   pip install -r requirements.txt
   ```
4. **Setup Environment Variables**:
   Ensure your `.env` file is present in the root directory.
5. **Run as a Task**:
   Go to the **Tasks** tab on PythonAnywhere and add a task to run your bot:
   ```bash
   workon my-bot-env && python main.py
   ```
   This will keep the bot running in the background.

## 🧱 Project Structure
- `main.py`: Entry point for the bot.
- `bot/handlers/`: Logic for users and admins.
- `bot/keyboards/`: Inline keyboards.
- `bot/states/`: FSM states for ordering.
- `bot/config.py`: Configuration helper.
- `bot/database.py`: SQLite persistence for orders.

## 👤 User Features
- `/start` to begin.
- `/cancel` to stop ordering at any time.
- Step-by-step order flow (Product -> Name -> Phone -> Location).
- Order confirmation summary.
- Status notifications.

## 🛠 Admin Features
- Receive new orders instantly.
- Inline buttons to Confirm or mark as Delivered.
- Automatic user notification on status change.
