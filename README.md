# Car Diagnosis Expert System

A desktop expert system that finds a likely car fault from a short series of questions, and shows the rules that led to it.

Built with a forward-chaining inference engine written from scratch: 31 rules, 27 questions, 15 possible faults.

## How it works

1. You choose a general symptom (starting, noises, electrical, overheating, smoke, brakes, transmission…).
2. Each answer becomes a fact and decides which question comes next.
3. After each answer the engine fires every rule whose conditions hold, until nothing new can be deduced. For example: *engine does not crank* + *headlights dim* → *battery discharged* → **Battery Failure**.
4. It stops at the first fault found, and lists the rules it used.

The knowledge is data, not code: rules are in `engine/rules.json` and questions in `engine/questions.json`.

## Run it

Python 3.11 or later, with Tkinter (included in the Windows and macOS installers).

```bash
pip install -r requirements.txt
python app.py
```

## Tests

```bash
python -m unittest discover tests
```

They answer the questionnaire in every possible way and check that every fault can be reached, that every opening symptom can lead to a diagnosis, and that no rule leads nowhere.

## Known limits

- Answers are yes or no: the system has no notion of uncertainty.
- It gives one fault, the first it can prove, even when several are possible.
- The rules come from general knowledge for a course project. They don't replace a mechanic.

## Context

AI coursework, Master 1 in Artificial Intelligence (2026), Saad Dahlab University, Blida 1.
By [Mohamed Amar Selmani](https://amarselmani.github.io).
