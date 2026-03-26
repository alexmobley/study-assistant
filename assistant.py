import os
from openai import OpenAI
from dotenv import load_dotenv
from utils import get_notes

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def ask(system_prompt, user_content):
    """Send a prompt to the OpenAI API and return the response."""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_content}
        ]
    )
    return response.choices[0].message.content

def generate_summary(notes):
    return ask(
        "You are a study assistant. Summarize the following notes clearly and concisely in 3-5 sentences.",
        notes
    )

def generate_quiz(notes):
    return ask(
        "You are a study assistant. Generate 5 multiple choice quiz questions based on the following notes. "
        "For each question provide 4 options (A, B, C, D) and indicate the correct answer at the end.",
        notes
    )

def generate_topics(notes):
    return ask(
        "You are a study assistant. Identify the 5 most important topics or concepts from the following notes. "
        "For each topic write 1-2 sentences explaining why it matters.",
        notes
    )

def main():
    notes = get_notes()

    if not notes:
        print("No notes provided. Exiting.")
        return

    print("\n--- Generating your study materials... ---\n")

    print("=" * 50)
    print("SUMMARY")
    print("=" * 50)
    print(generate_summary(notes))

    print("\n" + "=" * 50)
    print("KEY TOPICS")
    print("=" * 50)
    print(generate_topics(notes))

    print("\n" + "=" * 50)
    print("QUIZ QUESTIONS")
    print("=" * 50)
    print(generate_quiz(notes))

    print("\n--- Done! ---")

if __name__ == "__main__":
    main()