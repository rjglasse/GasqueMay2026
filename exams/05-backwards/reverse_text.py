#!/usr/bin/env python3
"""Generate the backwards exam by reversing wordy English source text.

The English source lives in this file (SOURCE below) — not in the dull-java
question bank, so the two exams can evolve independently. The wordier the
English, the harder the resulting reversed question is to parse.

Run from this directory:
    python3 reverse_text.py
Outputs: ./questions/*.tex
"""

from __future__ import annotations

import os
import re

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "questions")


# Each entry: slug -> (question_text, choices, correct_idx_or_letter)
#   - question_text may contain \texttt{...}, \lstinline|...|, \textbf{...}
#   - choices is either:
#       - a list of 4 strings (rendered as a \begin{choices} block)
#       - a tuple ("grid", [A, B, C, D]) (rendered as \choicegrid)
#       - a tuple ("lst", "code") followed by 4 choices — code is a verbatim
#         lstlisting block placed between question and choices
#   - correct is the 0-based index into the choices list, or the letter for grids
SOURCE = [
    (
        "var-02",
        r"Looking carefully at the following four candidate Java declarations, identify the single line of code that correctly stores the floating-point value \texttt{3.14} into a properly typed variable without producing any compilation error whatsoever",
        None,
        [
            r"\lstinline|int pi = 3.14;|",
            r"\lstinline|double pi = 3.14;|",
            r"\lstinline|char pi = 3.14;|",
            r"\lstinline|boolean pi = 3.14;|",
        ],
        1,
    ),
    (
        "var-03",
        r"Given that the Java arithmetic operator \texttt{/} behaves quite differently depending on whether its operands are integers or floating-point numbers, what is the precise resulting value of evaluating the expression \texttt{7 / 2} all by itself",
        None,
        ("grid", ["3.5", "3", "4", "Runtime error"]),
        "B",
    ),
    (
        "ctrl-01",
        r"After the small loop shown immediately below this question text has finished executing all of its iterations completely, exactly how many asterisk characters will have been written to standard output in total",
        ("lst", "for (int i = 0; i < 5; i++) {\n    System.out.print(\"*\");\n}"),
        ("grid", ["4", "5", "6", "Infinite loop"]),
        "B",
    ),
    (
        "ctrl-03",
        r"Once the short Java code fragment printed just underneath this question runs to completion without throwing any kind of exception, what is the final integer value held by the variable named \texttt{sum}",
        ("lst", "int sum = 0, i = 1;\nwhile (i <= 4) { sum += i; i++; }"),
        ("grid", ["6", "9", "10", "12"]),
        "C",
    ),
    (
        "meth-02",
        r"Among the four candidate method signatures listed below, please select the single one that correctly declares a method named \texttt{add} which accepts exactly two parameters of type \texttt{int} and returns a single value of type \texttt{int}",
        None,
        [
            r"\lstinline|void add(int a, int b)|",
            r"\lstinline|int add(int a, int b)|",
            r"\lstinline|int add(a, b)|",
            r"\lstinline|add int(int a, int b)|",
        ],
        1,
    ),
    (
        "meth-03",
        r"Method overloading is a well-known Java feature allowing several different methods to share the same identifier; which of the following four descriptions most accurately matches that particular language concept",
        None,
        [
            r"Two methods placed in two different classes that happen to share both the same name and the same parameter list",
            r"Two distinct methods declared inside the same class with the same name but with different parameter types",
            r"A single method that calls itself recursively in order to compute some result by repeated reduction",
            r"Any ordinary method whose declared return type happens to be the special keyword \texttt{void}",
        ],
        1,
    ),
    (
        "arr-01",
        r"Considering the freshly allocated Java array declared with the statement \lstinline|int[] arr = new int[8]|, what is the valid integer index that you would use to access the very \textbf{last} element of that array",
        None,
        [
            r"8",
            r"7",
            r"0",
            r"It depends on the values currently stored inside the array",
        ],
        1,
    ),
    (
        "arr-02",
        r"When the short Java fragment shown immediately below this question is compiled and then executed successfully, what is the integer value written to standard output by the final \texttt{println} call",
        ("lst", "int[] nums = {10, 20, 30, 40, 50};\nSystem.out.println(nums[2]);"),
        ("grid", ["20", "30", "40", "Runtime error"]),
        "B",
    ),
    (
        "oop-01",
        r"Given the tiny class declaration shown directly beneath this question, which one of the following four statements correctly instantiates a brand new \texttt{Dog} object on the heap using the constructor that takes a name",
        ("lst", "class Dog { Dog(String name) { ... } }"),
        [
            r"\lstinline|Dog rex;|",
            r"\lstinline|Dog rex = Dog(\"Rex\");|",
            r"\lstinline|Dog rex = new Dog(\"Rex\");|",
            r"\lstinline|new Dog rex = Dog(\"Rex\");|",
        ],
        2,
    ),
    (
        "oop-02",
        r"Inside the body of an ordinary non-static instance method belonging to some user-defined Java class, what exactly does the special keyword \texttt{this} refer to during program execution at runtime",
        None,
        [
            r"The immediate superclass of the class currently defining this method",
            r"The class itself, considered as a container for its static members",
            r"The current object on which the enclosing instance method was originally invoked",
            r"The value that the enclosing method is going to return to its caller",
        ],
        2,
    ),
]


# -------------------------------------------------------------------------- #
# Reversal logic (text fields only; lstlisting blocks are emitted verbatim).
# -------------------------------------------------------------------------- #

OPAQUE_TOKEN_RE = re.compile(
    r"\\textbf\{([^}]*)\}"        # group 1: textbf — content reversed
    r"|\\texttt\{([^}]*)\}"       # group 2: texttt — opaque
    r"|\\lstinline\|([^|]*)\|"    # group 3: lstinline — opaque
    r"|\\&"                         # raw '&'
)


def tokenise(text: str) -> list[tuple[str, str]]:
    tokens: list[tuple[str, str]] = []
    i = 0
    for m in OPAQUE_TOKEN_RE.finditer(text):
        for c in text[i:m.start()]:
            tokens.append(("char", c))
        if m.group(1) is not None:
            tokens.append(("textbf", m.group(1)))
        elif m.group(2) is not None:
            tokens.append(("texttt", m.group(2)))
        elif m.group(3) is not None:
            tokens.append(("lstinline", m.group(3)))
        else:
            tokens.append(("amp", ""))
        i = m.end()
    for c in text[i:]:
        tokens.append(("char", c))
    return tokens


def render(tokens: list[tuple[str, str]]) -> str:
    parts = []
    for kind, val in tokens:
        if kind == "char":
            parts.append(val)
        elif kind == "textbf":
            parts.append(f"\\textbf{{{val}}}")
        elif kind == "texttt":
            parts.append(f"\\texttt{{{val}}}")
        elif kind == "lstinline":
            parts.append(f"\\lstinline|{val}|")
        elif kind == "amp":
            parts.append("\\&")
    return "".join(parts)


def reverse_field(text: str) -> str:
    tokens = tokenise(text)
    reversed_tokens = []
    for tok in reversed(tokens):
        kind, val = tok
        if kind == "textbf":
            reversed_tokens.append(("textbf", val[::-1]))
        else:
            reversed_tokens.append(tok)
    return render(reversed_tokens)


# -------------------------------------------------------------------------- #
# Per-question rendering.
# -------------------------------------------------------------------------- #

def render_question(slug: str, q_text: str, code_block, choices, correct) -> str:
    out: list[str] = []
    out.append(f"\\question[1] ?{reverse_field(q_text)}")
    if code_block is not None and code_block[0] == "lst":
        out.append("\\begin{lstlisting}")
        out.append(code_block[1])
        out.append("\\end{lstlisting}")

    if isinstance(choices, tuple) and choices[0] == "grid":
        a, b, c, d = (reverse_field(x) for x in choices[1])
        out.append(f"\\choicegrid{{{a}}}{{{b}}}{{{c}}}{{{d}}}{{{correct}}}")
    else:
        out.append("\\begin{choices}")
        for idx, choice in enumerate(choices):
            cmd = "CorrectChoice" if idx == correct else "choice"
            out.append(f"  \\{cmd} {reverse_field(choice)}")
        out.append("\\end{choices}")

    return "\n".join(out) + "\n"


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    for slug, q_text, code_block, choices, correct in SOURCE:
        path = os.path.join(OUT_DIR, f"{slug}.tex")
        with open(path, "w", encoding="utf-8") as f:
            f.write(render_question(slug, q_text, code_block, choices, correct))
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
