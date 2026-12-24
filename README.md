<p align="center">
  <img src="docs/pictures/banner.gif" width="828" alt="A grey pixel elephant in a bumblebee scarf, walks through a town from morning to night">
</p>

<p align="center">
  <b>He's a habit tracker. He's a planner. He thinks he's just an elephant.</b><br>
  Finish something real, and his world gets bigger.
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.15-f6c844?style=flat-square&labelColor=3e3c4e">
  <img alt="macOS" src="https://img.shields.io/badge/macOS-desktop%20pet-e8b0b8?style=flat-square&labelColor=3e3c4e">
  <img alt="Costs nothing to run" src="https://img.shields.io/badge/cost%20to%20run-zero-9fd3c7?style=flat-square&labelColor=3e3c4e">
  <img alt="No account" src="https://img.shields.io/badge/account-none-b9a2dc?style=flat-square&labelColor=3e3c4e">
</p>

## Meet the elephant

Most habit trackers are a list that makes you feel bad. This one is somebody you'd like to see again.

He's a pixel pet who lives on your Mac desktop, behind your windows. He strolls, naps, wears a bumblebee scarf, and has opinions. You tell him what you want from life. He helps you break it into something small enough to do today. When you do it, he earns lanterns and coins, goes on adventures, and comes home with a story.

**You name him.** It's one of the first things he asks. Mine is called Pookie pie, so that's the name you'll see in the pictures.

He never gets sick, never counts streaks, and never tells you off. Miss a day, and he's still pleased to see you.

<p align="center">
  <img src="docs/pictures/moods.gif" width="828" alt="Six moods: he strolls, sits with you, does paperwork, naps, gets picked up and dresses up">
</p>

## Why I built him

I need a lot of stimulation to get things done in a day, so I wanted a habit tracker made for me.

It got out of hand, in a good way. It's now a whole desktop assistant that helps me do what I'm keenest to do every day, which is learn. My elephant brings me the news, and his friends in the park tell me facts.

But the main point was to build something I'd want to come back to. So I filled it with my favourite things: adventures, mysteries, giving gifts, writing letters to each other. If it would pull me in, it went in.

*Swati*

## From a life goal to today

One tree, five steps: **life, year, month, week, day.** Tick a task at the bottom, and everything above it moves.

<p align="center">
  <img src="docs/pictures/goals.png" width="700" alt="The goals page: a staircase from Life to Today, and a tree of goals underneath">
</p>

## A world that grows when you do

<p align="center">
  <img src="docs/pictures/from-above.gif" width="828" alt="Seen from above, he walks from his house past four shops to the park">
</p>

| | |
|:---:|:---:|
| <img src="docs/pictures/park.png" alt="The park, with a cheetah on a bench telling a fact"> | <img src="docs/pictures/shops.png" alt="The street of shops at night"> |
| **The park.** Seven friends, each with a subject. Guess first, then get a true fact and the point of it. Keep the good ones as flashcards. | **The shops.** Coins come only from things you finished. Spend them on scarves, hats, plants and one iced bun. |
| <img src="docs/pictures/world.png" alt="His world at sunset, with most places still dark"> | <img src="docs/pictures/home.png" alt="Inside his house"> |
| **His world.** Eight places, and seven start in the dark. Finished days earn the lanterns that open them. | **His house.** Everything you give him ends up here, and so does everything he finds. |

And there's more behind the doors:

- **A mystery** in 112 pages. It moves on when you do.
- **A letter every day**, and a page for writing back.
- **Small brave things**, one a day, because luck mostly finds people who said hello.
- **Ten world headlines a day**, and then it stops.
- **A sky that's in step with yours.** Morning, sunset and night, worked out from your clock.
- **Days as pictures.** Each month tells how something evolved, such as computers, flight or a star.
- **Something hidden.** No hints.

## Three rules it's built on

1. **Reward the attempt.** No streaks, no red marks. Nothing you've earned is taken away.
2. **Your life is private.** Goals, habits and letters stay in a folder on your own Mac. No account, no tracking. It goes online once a day for the headlines, and otherwise only when you click a link.
3. **It costs nothing to run.** No subscription, no server, no AI inside. Every joke was written ahead.

## Under the hood

| | |
|---|---|
| **Python + PySide6** | the windows, the drawing and the clicks |
| **Pixel art made of letters** | every picture is a grid of text: `g` is grey, `y` is his yellow scarf |
| **Rules apart from looks** | `park.py` knows the rules of the park, and `park_map.py` only draws it |
| **Plain files on your Mac** | with a daily copy, kept for 14 days, so nothing you wrote gets lost |

This is his eye, straight from [`elephant_art.py`](elephant_art.py). `e` is the eye, and `W` is the sparkle:

```
ggoooggg
ggeWWggg
ggeeeggg
ggoeeggg
```

About 26,000 lines in 103 files. [Here's what each one does](docs/the-files.md). New to code? Start with [`learn/pocket_pookie.py`](learn/pocket_pookie.py), a tiny elephant to practise on.

## Bring him home

You need a Mac and Python. He was built on macOS 26 with Python 3.15, and hasn't been tried on others yet.

```
git clone https://github.com/contactswatirajmohan-creator/pixel-elephant.git
cd pixel-elephant
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python elephant.py
```

Drag him to move him, double click for your habits, and right click for everything else. For a Dock icon that calls him, run `.venv/bin/python make_app.py`.

## How it was made

I came up with him, decided what he should be, used him, and sent him back until he felt right. [Claude Code](https://claude.com/claude-code) wrote the code. It started on 22 December 2026 as a [grey square](square.py) that couldn't do anything, and [the commits](../../commits/main) show each step since.

It's the first project in a series: build something with Claude Code every week, and have fun doing it.

**Next:** more things in the shops. **One day:** friends with animals of their own, who can visit.

## Make him yours

He's open source, under the [MIT licence](LICENSE). Use him, change him, share him, or turn him into a cheetah. The easiest places to start are [`lines.py`](lines.py), which holds most of what he says, and [`elephant_art.py`](elephant_art.py), which holds what he looks like.

<sub>The pictures show invented goals. Headlines come from BBC News, are fetched by your own Mac and link to the BBC. This project isn't connected with the BBC. Facts link to Wikipedia, and his books to Project Gutenberg.</sub>
