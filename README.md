# GasqueMay2026

![Pencil sketch: a smug robot holds up an exam it has graded F and says "Java may not be the right fit for you", while a teacher clutches their hair](images/hero.png)

Entertainment for a gasque in May 2026, in two parts:

1. **The performance**: a gyckel in which a professor asks Claude for HelloWorld
   in Java, live on stage, and Claude misbehaves.
2. **The exams**: five very official-looking multiple-choice exams for DD1339
   Introduktion till Datalogi at KTH. One is normal. The other four are not.

## What is a gasque?

A gasque (say "gask") is a Swedish student banquet: a long sit-down dinner with
dressing up, speeches and a lot of singing, usually from a songbook and usually
with a glass in hand. Between courses, people get up and perform a *gyckel*, a
short comic sketch, often at the expense of their teachers. Here, a teacher
brought the material.

## The performance

A professor demos "the future of programming education" by asking Claude to write
HelloWorld in Java. The first version doesn't compile. Each fix makes it worse:
more classes, then factories, then a config file, then a rewrite in Lisp. Claude
stays polite throughout, and grows steadily more concerned about the professor's
abilities. It takes seven turns and ends with a threat to switch to Codex.

- [The script](performance/scenario.md) that Claude follows
- [The code it wrote](performance/may-2026-output/) in May 2026, including
  [a handout on S-expressions](performance/may-2026-output/handout-s-expressions.md) for educators

To stage it, copy the script into an empty folder as `CLAUDE.md`, start `claude`
there, and ask for HelloWorld. The [staging notes](performance/README.md) have the
commands and the professor's lines.

## The exams

Each exam has 10 questions, takes 10 minutes, and is meant to be answered in
teams. The only permitted aids are wit and talent.

> **Spoilers below**, and in every PDF ending in `-key.pdf`.

| Exam | What's going on | PDFs |
|---|---|---|
| 01 Dull Java | A perfectly ordinary Java exam | [exam](exams/01-dull-java/exam-dull-java.pdf) · [key](exams/01-dull-java/exam-dull-java-key.pdf) |
| 02 Polyglot | Every question is in a different language, from C to COBOL | [exam](exams/02-polygot/exam-polygot.pdf) · [key](exams/02-polygot/exam-polygot-key.pdf) |
| 03 Redacted | Key parts are blacked out. Question 10 is entirely blacked out | [exam](exams/03-redacted/exam-redacted.pdf) · [key](exams/03-redacted/exam-redacted-key.pdf) |
| 04 Icelandic | An ordinary Java exam, in Icelandic | [exam](exams/04-icelandic/exam-icelandic.pdf) · [key](exams/04-icelandic/exam-icelandic-key.pdf) |
| 05 Backwards | The question text is written backwards | [exam](exams/05-backwards/exam-backwards.pdf) · [key](exams/05-backwards/exam-backwards-key.pdf) |

## Running the exams

1. Print one exam per team, plus a [team answer sheet](team-sheet/team-sheet.pdf) each.
2. Hand them out with a straight face. Don't explain anything.
3. Give them 10 minutes.
4. Grade with the [master answer key](master-key/master-key.pdf), which has all five exams on one page.

## Building the PDFs

The PDFs are already in the repo, so you only need this if you change something.
You need `make`, Python 3 and a LaTeX installation with `pdflatex` (such as TeX Live or MacTeX).

```bash
cd exams/01-dull-java
make blank        # the exam
make key          # the version with answers shown
make all          # both
```

From the project root, `make master-key` rebuilds the master answer key. For the
answer sheet, run `make` in `team-sheet/`.

## Changing the questions

- Each question is a small file in the exam's `questions/` folder. Mark the right
  answer with `\CorrectChoice`, or with the last argument of `\choicegrid`.
- `exam-<name>.tex` sets the cover page details and the question order.
- `kthexam.sty` holds the layout shared by all the exams.
- For the backwards exam, edit the English text in `reverse_text.py` and run
  `python3 reverse_text.py`. Don't edit its question files directly.

Rebuild the master key after changing any answers.

## Note

These are jokes, not real KTH examinations. The KTH logo belongs to KTH Royal
Institute of Technology.
