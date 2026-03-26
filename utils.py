from pypdf import PdfReader

def load_from_file(filepath):
    """Load notes from a .txt or .pdf file."""
    if filepath.endswith(".pdf"):
        reader = PdfReader(filepath)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        return text.strip()
    elif filepath.endswith(".txt"):
        with open(filepath, "r") as f:
            return f.read().strip()
    else:
        raise ValueError("Only .pdf and .txt files are supported.")

def get_notes():
    """Ask the user how they want to input notes."""
    print("\n=== AI Study Assistant ===")
    print("How would you like to input your notes?")
    print("1. Paste text directly")
    print("2. Load from a file (.txt or .pdf)")
    choice = input("\nEnter 1 or 2: ").strip()

    if choice == "1":
        print("\nPaste your notes below. When done, type END on a new line and press Enter:")
        lines = []
        while True:
            line = input()
            if line.strip() == "END":
                break
            lines.append(line)
        return "\n".join(lines)

    elif choice == "2":
        filepath = input("\nEnter the path to your file: ").strip()
        return load_from_file(filepath)

    else:
        print("Invalid choice. Try again.")
        return get_notes()