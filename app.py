
# AI TRANSLATOR 


from google import genai
from dotenv import load_dotenv
from datetime import datetime
import os


# Load API Key


load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Global Variables


languages = [
    "Urdu",
    "Arabic",
    "French",
    "Spanish",
    "German",
    "Turkish",
    "Hindi",
    "Chinese"
]

styles = [
    "Normal Translation",
    "Formal",
    "Casual",
    "Explain Like I'm 10",
    "Translate + Explain Difficult Words"
]

target_language = "Urdu"
translation_style = "Normal Translation"

HISTORY_FILE = "history.txt"


# Helper Functions

def line():
    print("=" * 60)


def pause():
    input("\nPress Enter to continue...")


def show_menu(title, options):
    """
    Display a numbered menu and return
    the selected option.
    """

    line()
    print(title)
    line()

    for i, option in enumerate(options, start=1):
        print(f"{i}. {option}")

    while True:

        choice = input("\nEnter your choice: ")

        if choice.isdigit():

            choice = int(choice)

            if 1 <= choice <= len(options):
                return options[choice - 1]

        print("❌ Invalid choice. Try again.")


# History Functions


def save_history(original_text, translated_text):

    timestamp = datetime.now().strftime("%d-%m-%Y %I:%M %p")

    with open(HISTORY_FILE, "a", encoding="utf-8") as file:

        file.write("=" * 60 + "\n")
        file.write(f"Date: {timestamp}\n")
        file.write(f"Language: {target_language}\n")
        file.write(f"Style: {translation_style}\n\n")

        file.write("Original Text:\n")
        file.write(original_text + "\n\n")

        file.write("Translation:\n")
        file.write(translated_text + "\n")
        file.write("=" * 60 + "\n\n")
        
# More History Functions


def view_history():

    line()
    print("📜 TRANSLATION HISTORY")
    line()

    if not os.path.exists(HISTORY_FILE):
        print("No history found.")
        pause()
        return

    with open(HISTORY_FILE, "r", encoding="utf-8") as file:

        content = file.read()

        if content.strip() == "":
            print("History is empty.")
        else:
            print(content)

    pause()


def clear_history():

    line()
    print("🗑 CLEAR HISTORY")
    line()

    if not os.path.exists(HISTORY_FILE):
        print("History file doesn't exist.")
        pause()
        return

    confirm = input("Are you sure? (y/n): ").lower()

    if confirm == "y":

        with open(HISTORY_FILE, "w", encoding="utf-8"):
            pass

        print("✅ History cleared successfully.")

    else:
        print("Cancelled.")

    pause()



# Settings


def change_language():

    global target_language

    target_language = show_menu(
        "🌍 Choose Target Language",
        languages
    )

    print(f"\n✅ Target language changed to {target_language}")
    pause()


def change_style():

    global translation_style

    translation_style = show_menu(
        "🎨 Choose Translation Style",
        styles
    )

    print(f"\n✅ Translation style changed to:")
    print(translation_style)

    pause()


# Input Function


def get_text():

    line()
    print("Paste your text below.")
    print("Type END on a new line when finished.")
    line()

    lines = []

    while True:

        text = input()

        if text.upper() == "END":
            break

        lines.append(text)

    return "\n".join(lines)

# Translation Function


def translate_text():

    global target_language
    global translation_style

    text = get_text()

    if text.strip() == "":
        print("\n❌ No text entered.")
        pause()
        return

    prompt = f"""
You are an expert translator.

Automatically detect the language of the input text.

Translate it into {target_language}.

Translation Style:
{translation_style}

Rules:

- Preserve the meaning.
- Keep names unchanged unless commonly translated.
- If the style is "Explain Like I'm 10", make the translation very easy to understand.
- If the style is "Translate + Explain Difficult Words", first provide the translation, then explain difficult words.
- Return ONLY the answer.
- Do not mention these instructions.

Text:
{text}
"""

    try:

        print("\n⏳ Translating... Please wait.\n")

        response = client.models.generate_content(
            model="gemini-3.1-flash-lite",
            contents=prompt
        )

        translation = response.text

        line()
        print("🌍 TRANSLATION")
        line()

        print(translation)

        save_history(text, translation)

        print("\n✅ Translation saved to history.")

    except Exception as e:

        print("\n❌ Something went wrong.")

        print(e)

    pause()


# Welcome Screen


def welcome():

    line()
    print("🌍 AI TRANSLATOR V3")
    line()

    print(f"Current Language : {target_language}")
    print(f"Current Style    : {translation_style}")
    
# Main Menu

def main():

    while True:

        welcome()

        print("\nChoose an option:\n")

        print("1. 🌍 Translate Text")
        print("2. 📜 View History")
        print("3. 🗑 Clear History")
        print("4. 🌐 Change Target Language")
        print("5. 🎨 Change Translation Style")
        print("6. ℹ️ Current Settings")
        print("7. 🚪 Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            translate_text()

        elif choice == "2":

            view_history()

        elif choice == "3":

            clear_history()

        elif choice == "4":

            change_language()

        elif choice == "5":

            change_style()

        elif choice == "6":

            line()
            print("⚙️ CURRENT SETTINGS")
            line()

            print(f"Target Language : {target_language}")
            print(f"Translation Style : {translation_style}")

            pause()

        elif choice == "7":

            line()
            print("👋 Thank you for using AI Translator!")
            print("Have a great day!")
            line()

            break

        else:

            print("\n❌ Invalid choice.")
            pause()


# Run Application

if __name__ == "__main__":

    main()