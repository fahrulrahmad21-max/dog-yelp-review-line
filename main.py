"""Write the dog's one-line Yelp review to /output/entry.txt.

The review is assembled from its named beats: the rating, what the
household gets right, the one recurring complaint, and the verdict.
"""

RATING = "4 stars."
PRAISE = "Dinner's on time and the couch fits us both"
COMPLAINT = (
    "but he keeps hiding my tennis ball in the laundry basket "
    "and calling it 'cleaning.'"
)
VERDICT = "Would live here again."

LINE = f"{RATING} {PRAISE}, {COMPLAINT} {VERDICT}"

# The competition gate accepts 1 to 199 characters.
assert 1 <= len(LINE) <= 199, len(LINE)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
