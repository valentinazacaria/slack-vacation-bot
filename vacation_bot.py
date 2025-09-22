from slack_bolt import App
import os

SLACK_BOT_TOKEN = os.environ.get("SLACK_BOT_TOKEN")

app = App(token=SLACK_BOT_TOKEN)

@app.event("message")
def auto_reply(message, say):
    if message.get("channel_type") == "im" and message.get("user"):
        say("🌴 Hola! Estoy de vacaciones hasta el 2/10. Para urgencias, escribí a #ar-uy-help-it o a @miguelangel.olivares ")

if __name__ == "__main__":
    app.start(port=3000)
