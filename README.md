# Turtle Foosball

A two-player, top-down football game played with discs, written in Python with the standard `turtle` module. First-year project for the Introduction to Programming course at the University of Coimbra (2023/2024), based on the course's starter code, by **Eduardo Navega**.

![Replay of a goal in VAR mode](docs/replay.png)

## Features

- Two players on the same keyboard
- Ball physics with wall and player collisions
- Goal detection and live scoreboard
- Match history saved to CSV
- "VAR" mode that replays a goal from a recorded file

## Run

Requires Python 3 with Tk. There is nothing to install with pip.

```bash
python foosball_alunos.py
python var_alunos.py
```

| Player | Move |
|---|---|
| Red | `W` `A` `S` `D` |
| Blue | Arrow keys |

Press `Esc` to end the match. `var_alunos.py` replays the included sample goal, `replay_golo_jv_3_ja_0.txt`.
