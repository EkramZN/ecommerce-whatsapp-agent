"""WhatsApp bot. Scan the QR code to connect."""
from neonize.client import NewClient
from neonize.events import ConnectedEv, MessageEv

from agent import reply

client = NewClient("session.db")


@client.event(ConnectedEv)
def on_connected(_: NewClient, __: ConnectedEv) -> None:
    """Print a message when WhatsApp is connected."""
    print("WhatsApp connected")


@client.event(MessageEv)
def on_message(bot: NewClient, event: MessageEv) -> None:
    """Answer private text messages."""
    source = event.Info.MessageSource
    if source.IsFromMe or source.IsGroup:
        return
    text = event.Message.conversation or event.Message.extendedTextMessage.text
    if text:
        bot.reply_message(reply(source.Chat.User, text), event)


if __name__ == "__main__":
    client.connect()
