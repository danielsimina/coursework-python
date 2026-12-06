chapter_16_concepts = {
    "Collective Behavior": (
        "Non-institutionalized, relatively spontaneous group activity "
        "not governed by established institutional rules."
    ),
    "Emergent Norm Theory": (
        "Explains how new shared norms develop in a crowd or group "
        "during an ambiguous or novel situation."
    ),
    "Resource Mobilization": (
        "Argues social movements succeed when they effectively gather "
        "money, leadership, networks, and organizational capacity."
    ),
    "Cultural Lag": (
        "The gap between rapid technological/material change and "
        "slower adjustments in norms, values, laws, or institutions."
    ),
    "Digital Divide": (
        "Unequal access to technology, reliable internet, and digital "
        "literacy across social classes, regions, and nations."
    ),
}


def print_flashcards(concepts: dict[str, str]) -> None:
    print("=== SOCI 1101 Ch. 16 Flashcards ===")
    for idx, (term, definition) in enumerate(concepts.items(), start=1):
        print(f"{idx}. {term}: {definition}")


def run_quiz() -> None:
    questions = [
        (
            "Which theory says new norms form situationally as people interact "
            "in an ambiguous crowd event?",
            "Emergent Norm Theory",
        ),
        (
            "What term describes the delay between fast tech innovation and "
            "slower shifts in laws or norms?",
            "Cultural Lag",
        ),
    ]
    score = 0
    for prompt, answer in questions:
        print(f"\nQ: {prompt}")
        user_ans = input("Your answer: ").strip()
        if user_ans.lower() == answer.lower():
            print("Correct!")
            score += 1
        else:
            print(f"Expected: {answer}")
    print(f"\nScore: {score}/{len(questions)}")


if __name__ == "__main__":
    print_flashcards(chapter_16_concepts)
    # Uncomment the line below to run the interactive quiz in your terminal:
    # run_quiz()chapter_16_concepts = {
    #     "Collective Behavior": (
    #         "Non-institutionalized, relatively spontaneous group activity "
    #         "not governed by established institutional rules."
    #     ),
    #     "Emergent Norm Theory": (
    #         "Explains how new shared norms develop in a crowd or group "
    #         "during an ambiguous or novel situation."
    #     ),
    #     "Resource Mobilization": (
    #         "Argues social movements succeed when they effectively gather "
    #         "money, leadership, networks, and organizational capacity."
    #     ),
    #     "Cultural Lag": (
    #         "The gap between rapid technological/material change and "
    #         "slower adjustments in norms, values, laws, or institutions."
    #     ),
    #     "Digital Divide": (
    #         "Unequal access to technology, reliable internet, and digital "
    #         "literacy across social classes, regions, and nations."
    #     ),
    # }
    #
    #
    # def print_flashcards(concepts: dict[str, str]) -> None:
    #     print("=== SOCI 1101 Ch. 16 Flashcards ===")
    #     for idx, (term, definition) in enumerate(concepts.items(), start=1):
    #         print(f"{idx}. {term}: {definition}")
    #
    #
    # def run_quiz() -> None:
    #     questions = [
    #         (
    #             "Which theory says new norms form situationally as people interact "
    #             "in an ambiguous crowd event?",
    #             "Emergent Norm Theory",
    #         ),
    #         (
    #             "What term describes the delay between fast tech innovation and "
    #             "slower shifts in laws or norms?",
    #             "Cultural Lag",
    #         ),
    #     ]
    #     score = 0
    #     for prompt, answer in questions:
    #         print(f"\nQ: {prompt}")
    #         user_ans = input("Your answer: ").strip()
    #         if user_ans.lower() == answer.lower():
    #             print("Correct!")
    #             score += 1
    #         else:
    #             print(f"Expected: {answer}")
    #     print(f"\nScore: {score}/{len(questions)}")
    #
    #
    # if __name__ == "__main__":
    #     print_flashcards(chapter_16_concepts)
    #     # Uncomment the line below to run the interactive quiz in your terminal:
    #     # run_quiz()