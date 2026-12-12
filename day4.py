
import os

def read_faq(path):
    f = open(path, "r")
    data = f.read()
    f.close()

    sections = data.split("##")
    answers = []

    for s in sections:
        if s.strip():
            parts = s.split("\n", 1)
            print(parts[0].strip())

            if len(parts) > 1:
                answers.append(parts[1].strip())

    print("\nFirst Answer:")
    print(answers[0])

path = os.path.join(os.path.dirname(__file__), "data", "faq.md")

read_faq(path)
