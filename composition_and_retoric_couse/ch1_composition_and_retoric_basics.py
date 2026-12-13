import re

TRANSITIONS = {
    "however",
    "therefore",
    "moreover",
    "furthermore",
    "consequently",
    "nevertheless",
}

FLASHCARDS = {
    "ethos": "Credibility, authority, and trustworthiness of the writer/speaker.",
    "pathos": "Appeal to the audience's emotions, beliefs, and values.",
    "logos": "Appeal to logic, reasoning, data, and evidence.",
    "audience": "The intended readers whose knowledge, values, and expectations shape a text.",
}


def flag_potential_run_ons(sentences: list[str]) -> list[str]:
  warnings = []
  for idx, s in enumerate(sentences, start=1):
    # Heuristic 1: Comma followed by conjunctive adverb without semicolon/period
    if re.search(
        r",\s*(" + "|".join(TRANSITIONS) + r")\b", s, re.IGNORECASE
    ):
      warnings.append(
          f"Sentence {idx}: Possible comma splice before transition word ->"
          f' "{s}"'
      )
    # Heuristic 2: Very long sentence with multiple commas and no FANBOYS conjunction
    comma_count = s.count(",")
    has_fanboys = bool(
        re.search(
            r"\b(for|and|nor|but|or|yet|so)\b", s.lower()
        )
    )
    if len(s.split()) >= 22 and comma_count >= 2 and not has_fanboys:
      warnings.append(
          f"Sentence {idx}: Long multi-clause sentence; check clause boundaries"
          f' -> "{s}"'
      )
  return warnings


sample_draft = [
    "Rhetoric helps writers adapt to their readers, however many drafts still"
    " need revision.",
    "Audience awareness shapes tone and evidence in an academic essay.",
    "The writer gathered statistics and interviewed students to build a clear"
    " argument for campus parking reform.",
]

for warning in flag_potential_run_ons(sample_draft):
  print(warning)

print("\nChapter 1 Key Terms:")
for term, definition in FLASHCARDS.items():
  print(f"- {term.title()}: {definition}")