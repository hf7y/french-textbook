# French Textbook

A French grammar review book in Markdown, and the site that shows it at
[hf7y.com/french-textbook](https://hf7y.com/french-textbook/).

- `sections/`: the 43 sections as scanned (OCR). These are the source; don't edit them.
- `data/sections/`: the sections checked and laid out cleanly so far, listed in `index.json`.
- `curriculum/`: one teaching unit per section (key points, book examples, a 50-minute plan, a quiz),
  checked against the book by `scripts/check_curriculum.py`. Start at [curriculum/README.md](curriculum/README.md).
- `teacher/`: a one-page [dashboard](https://hf7y.com/french-textbook/teacher/) for
  today's focus and after-class notes. It saves in the browser only.

## Reading it from a program

Two JSON lists give every section's `id`, `title` and `path`; each path is plain
Markdown under the same address.

```
curl -s https://hf7y.com/french-textbook/sections/index.json
curl -s https://hf7y.com/french-textbook/sections/08-devoir.md
curl -s https://hf7y.com/french-textbook/data/sections/index.json
```

## Adding a checked section

Copy `sections/<id>.md` to `data/sections/<id>.md`, start it with `id`, `title` and
`source` as the others do, and add it to `data/sections/index.json`. Fix scanning
errors but keep the book's meaning, examples and accents; mark anything unreadable
with `<!-- OCR uncertainty: ... -->`. Then run `python3 scripts/validate_dataset.py`.

## A 50-minute lesson

1. Opening: date, weather, greetings, a warmup question.
2. Short-answer quiz on the previous topic, 15 minutes at most.
3. Review game, usually Kahoot.
4. New topic: slides, matching notes, a graphic organizer, listening.
5. Activity: charades, information gap, hangman, Pictionary, word search, interviews, Jacques a dit.
6. Exit assignment.

A fifth day in the week goes to culture (reading, video or listening, then discussion) or a test.
