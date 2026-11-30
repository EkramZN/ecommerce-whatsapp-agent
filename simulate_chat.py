"""Test the agent in the terminal without a phone."""
from agent import reply


def main() -> None:
    """Run the terminal chat until the user types exit."""
    phone = input("Phone number (any number): ").strip() or "201000000000"
    while True:
        message = input("You: ").strip()
        if message.lower() == "exit":
            break
        if message:
            print(f"Agent: {reply(phone, message)}\n")


if __name__ == "__main__":
    main()
