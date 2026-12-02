# Stats 2, Quiz 2: from zero to exam-ready

A free, static study site for **Quiz 2** of IIT Madras *Statistics for Data Science II* (weeks 1 to 8). Weeks 5 to 8 carry about 70% of the marks and get the deepest lessons and most practice.

**Live site:** https://jatinprajapati7869.github.io/stats2-quiz2-prep/

You can start with no prior knowledge of the later weeks. Every lesson walks from prerequisites and a real-life analogy to a tiny worked example, then the formula, with an interactive check after each part. Every practice and graded assignment question is solved in an 8-step tutor format. New practice questions (numeric, MCQ and MSQ) are checked in the browser.

## What's on the site

- **28 lessons** across weeks 1 to 8, with a "Start here" journey, a 10-day plan and a 4-day crash plan
- **Solved assignment questions** for every practice (PA) and graded (GA) problem, plus variations and a new practice item on each page
- **New practice banks**, an **adaptive quiz** that reports weak subtopics, and **two timed 60-minute mock papers** weighted 70% weeks 5–8 and 30% weeks 1–4
- **Flashcards** with a Leitner schedule and CSV export, a **mistake log**, **progress** tracking, a **formula sheet**, **confused pairs**, a **glossary**, a **last-night review**, and an interactive lab (PDF/CDF sliders and a CLT simulation)
- Math is rendered with [KaTeX](https://katex.org/). Progress is stored only in your browser (`localStorage`).

## Study path

1. Read [How to use this site](how.html) (retrieval practice, spacing, interleaving, worked-example fading).
2. Pick a [study plan](plan.html).
3. Work week by week: lesson path, then the solved assignments (try first), then new practice.
4. Sit both [timed mocks](mock.html?paper=1), clear the [mistake log](mistakes.html), and read the [last-night review](lastnight.html).

## Run it locally

There is no build step for visitors. Open `index.html` in a browser, or serve the folder (needed for some browsers to load local JSON-like scripts):

```bash
python3 -m http.server 8000
```

Then visit `http://localhost:8000/`.

To regenerate the HTML from the Python content modules (maintainers):

```bash
cd tools && python3 build.py
python3 ../../verify/math_check.py
```

Content lives in `tools/content/w1.py` … `w8.py`. Writer conventions are in the sibling `CONTRIBUTING.md` of the working tree (not required to use the site).

## Accuracy notes

Every numeric answer was recomputed with Python (sympy/scipy). Where an official key rounds oddly, the PDF is garbled, or a printed density is not strictly valid, the page itself flags the issue. Lecture transcripts for week 6 were not in the source Drive folder; week 6 follows the 2024 slides and the assignments.

This is an unofficial study aid, not an official IIT Madras course page.

## Licence

Site code and original explanations are for personal exam preparation. Course slides, assignment wording and official solutions remain the property of IIT Madras / the course instructors.
