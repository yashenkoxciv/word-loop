# Word Loop

**One word. Two minds. Full circle.**

Word Loop is a local, two-player word-association game built with Python and [Flet](https://flet.dev/). Players take turns saying related nouns, trying to return to the starting word. Two large player buttons keep track of whose turn it is, while the app handles timekeeping, turn counts, and scores.

## Screenshot

<img src="docs/screenshots/word-loop.png" alt="Word Loop on an iPhone-sized screen: starting word, word category, two player buttons, and game navigation in dark mode" width="360">

*Game setup in the iPhone 6.9-inch portrait preview.*

## Features

- **Two-player, same-device play:** tap your own button to start your turn and end your opponent’s.
- **A calmer game screen:** only the total game clock is visible, with whole-second updates, turn counts, and a subtle active-player highlight. No live personal timers or pace warnings.
- **Background turn timing:** each turn’s duration is still recorded and available in completed-game details.
- **An always-visible starting word:** choose a suggestion or enter your own noun.
- **Four word categories:** Easy, Conceptual, Philosophical, and Domestic.
- **Three languages:** English, Russian, and Kazakh (Қазақша), including the interface and starting-word suggestions.
- **One-tap victory:** pressing “Back to the first word!” immediately awards the current player the win and saves the result.
- **Player names and scores:** personalize both player profiles and track cumulative wins.
- **Game history:** review starting words, winners, total time, turn counts, and individual turn durations.
- **Pause and resume**, plus light, dark, and device-matched themes.
- **Offline storage:** no account or internet connection is needed for gameplay.

## How to play

1. Open **Settings** to choose a language and set the two player names.
2. On **Game**, choose a word category, shuffle suggestions, or enter a custom noun.
3. Say the starting word aloud. The player taking the first association turn taps their own panel before thinking.
4. Say an associated noun. The next player taps their own panel to end the previous turn and start theirs.
5. Continue alternating, using nouns for each association.
6. When the current player returns to the starting word, press **“Back to the first word!”** Their win is recorded immediately, including the final turn’s time.
7. View the result in **History**, or select **Play again** for another round.

There is no time limit. Players judge whether nouns and associations are acceptable together; the app does not listen to or validate spoken words.

**Pause** stops timekeeping until play resumes. Leaving an unfinished game does not add a result or change scores.

## Data and privacy

Completed games are stored in a local FletBase database. Player names, language, and appearance preferences are stored with Flet’s SharedPreferences.

- Data stays in the browser or installed app where you play; it does not sync between devices.
- Scores belong to the two player profiles. Renaming a profile keeps its score, while historical games retain the names used at the time.
- An in-progress game is held in memory and resets when the app restarts.
- Browser data may be removed when site storage is cleared. Preview and installed or published versions have separate storage.

## Project structure

```text
src/
├── main.py                 # Entry point, logging, and page themes
├── app.py                  # App contexts, routes, and timer updates
├── state.py                # Observable state and game actions
├── game.py                 # Timing, formatting, and validation rules
├── models.py               # Immutable settings and game records
├── storage.py              # Local database and preferences
├── data.py                 # Starting-word lists
├── i18n.py                 # English/Russian copy and language helpers
├── i18n_kk.py              # Kazakh translations
├── theme.py                # Shared design tokens
├── components/             # Reusable game controls and screen shell
├── views/                  # Game, history, details, and settings screens
└── assets/icon.svg         # App icon

docs/screenshots/word-loop.png
pyproject.toml              # Dependencies and Flet project configuration
```

The app uses Flet’s declarative components, hooks, observable shared state, and router. Persistence is provided by `fletbase-sdk` and Flet SharedPreferences.
