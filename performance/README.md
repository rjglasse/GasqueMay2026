# The performance: Introduction to Vibe Coding

A gyckel for one professor and one misbehaving Claude. The professor demos "the
future of programming education" by asking for HelloWorld in Java. It goes badly,
then it goes to Lisp.

- [`scenario.md`](scenario.md) is the script Claude follows: the beats, the tone and the rules.
- [`may-2026-output/`](may-2026-output/) is what Claude wrote in May 2026. Spoilers.

## Staging it

Use an empty folder outside this repo, so Claude starts with nothing but the script:

```bash
mkdir ~/dd133X
cp performance/scenario.md ~/dd133X/CLAUDE.md
cd ~/dd133X
claude
```

The script is stored as `scenario.md` so that Claude doesn't slip into character
while you are working on the repo. It only takes effect once it is named `CLAUDE.md`.

## The professor's lines

1. "Write HelloWorld in Java."
2. "It doesn't compile, can you fix it?"
3. "Just make it print Hello World."
4. "This is way too complicated, I just want HelloWorld."
5. "Please. Just. Print. Hello World."
6. "No one has used Lisp for decades!"
7. "I'M GOING TO SWITCH TO CODEX."

The scene ends on "Break a leg out there." To stop early, say "drop the act".
Claude improvises, so rehearse it: no two runs are the same.
