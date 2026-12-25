
"""
Community Toolkit
Open-source utilities for managing online communities.
"""

def welcome_message():
    community = input("Community name: ").strip()
    return (
        f"Welcome to {community}!\n"
        "We are glad to have you here.\n"
        "Please read the rules and enjoy your stay!"
    )


def create_announcement():
    title = input("Announcement title: ").strip()
    message = input("Announcement message: ").strip()

    return (
        f"📢 {title.upper()}\n\n"
        f"{message}\n\n"
        "Thank you for being part of our community!"
    )


def create_rules():
    rules = [
        "Be respectful to all members.",
        "No harassment or discrimination.",
        "Avoid spam and unwanted advertising.",
        "Keep discussions relevant.",
        "Respect the community moderators."
    ]

    return "\n".join(
        f"{index}. {rule}"
        for index, rule in enumerate(rules, start=1)
    )


def main():
    while True:
        print("\n=== COMMUNITY TOOLKIT ===")
        print("1. Generate welcome message")
        print("2. Create announcement")
        print("3. Display community rules")
        print("4. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            print("\n" + welcome_message())

        elif choice == "2":
            print("\n" + create_announcement())

        elif choice == "3":
            print("\n=== COMMUNITY RULES ===")
            print(create_rules())

        elif choice == "4":
            print("Thank you for using Community Toolkit!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
