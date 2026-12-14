from dataclasses import dataclass


@dataclass
class RhetoricalAnalysis:
    topic: str
    audience: str
    purpose: str
    context: str
    genre: str
    stance: str

    def summary(self) -> str:
        return (
            "\n--- Rhetorical Situation Brief ---\n"
            f"Topic / Issue : {self.topic}\n"
            f"Audience      : {self.audience}\n"
            f"Purpose       : {self.purpose}\n"
            f"Context       : {self.context}\n"
            f"Genre         : {self.genre}\n"
            f"Stance / Claim: {self.stance}\n"
        )


QUIZ_BANK = [
    {
        "question": "Which element of the rhetorical situation focuses on what motivates the writer to respond right now?",
        "options": {
            "A": "Context / Exigence",
            "B": "Font and formatting",
            "C": "Works Cited page",
            "D": "Word count",
        },
        "answer": "A",
        "explanation": "Context (and exigence) refers to the timing, events, and ongoing conversation prompting the argument.",
    },
    {
        "question": "An appeal that builds credibility, fairness, and trustworthiness is primarily:",
        "options": {
            "A": "Pathos",
            "B": "Ethos",
            "C": "Logos",
            "D": "Alliteration",
        },
        "answer": "B",
        "explanation": "Ethos establishes the writer's credibility and character; pathos targets emotion/values; logos uses logic and evidence.",
    },
    {
        "question": "Why should you define your audience before drafting your thesis?",
        "options": {
            "A": "To avoid taking a clear stand",
            "B": "To choose evidence, tone, and framing that address their assumptions and needs",
            "C": "So you don't have to cite sources",
            "D": "To replace topic sentences",
        },
        "answer": "B",
        "explanation": "Effective rhetoric adapts reasons, tone, and background context to what your audience knows, values, or doubts.",
    },
]


def run_quiz() -> None:
    score = 0
    print("\n=== ENGL 1101 Chapter 2 Quick Check ===")
    for idx, item in enumerate(QUIZ_BANK, start=1):
        print(f"\nQ{idx}. {item['question']}")
        for key, text in item["options"].items():
            print(f"  {key}) {text}")
        choice = input("Your answer (A/B/C/D): ").strip().upper()
        if choice == item["answer"]:
            print("Correct!")
            score += 1
        else:
            print(f"Not quite — answer is {item['answer']}.")
        print(f"Note: {item['explanation']}")
    print(f"\nScore: {score}/{len(QUIZ_BANK)}\n")


def build_rhetorical_brief() -> None:
    print("\n=== Rhetorical Situation Builder ===")
    brief = RhetoricalAnalysis(
        topic=input("What issue or topic are you writing about? ").strip(),
        audience=input("Who is your primary audience (and what do they care about)? ").strip(),
        purpose=input("What is your purpose (inform, persuade, analyze, propose)? ").strip(),
        context=input("What current events, course prompt, or conversation shape this? ").strip(),
        genre=input("What genre are you writing (op-ed, academic essay, memo, speech)? ").strip(),
        stance=input("What is your working claim or thesis? ").strip(),
    )
    print(brief.summary())


def main() -> None:
    while True:
        print("Select an option:")
        print("1. Run Chapter 2 practice quiz")
        print("2. Build a rhetorical situation brief for a draft")
        print("3. Exit")
        choice = input("> ").strip()
        if choice == "1":
            run_quiz()
        elif choice == "2":
            build_rhetorical_brief()
        elif choice == "3":
            break
        else:
            print("Enter 1, 2, or 3.\n")


if __name__ == "__main__":
    main()