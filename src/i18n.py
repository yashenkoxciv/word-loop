"""English, Russian and Kazakh interface copy and count formatting."""
from i18n_kk import COPY_KK

LANGUAGES = {"en": "English", "ru": "Русский", "kk": "Қазақша"}

COPY = {
    "game": ("Game", "Игра"),
    "history": ("History", "История"),
    "settings": ("Settings", "Настройки"),
    "tagline": ("One word. Two minds. Full circle.", "Одно слово. Два игрока. Полный круг."),
    "start_word": ("STARTING WORD", "НАЧАЛЬНОЕ СЛОВО"),
    "choose_word": ("Choose your starting point", "С чего начнём?"),
    "category": ("Word category", "Категория слов"),
    "easy": ("Easy", "Простые"),
    "conceptual": ("Conceptual", "Концептуальные"),
    "philosophical": ("Philosophical", "Философские"),
    "domestic": ("Domestic", "Бытовые"),
    "custom": ("Custom", "Своё слово"),
    "shuffle": ("Another word", "Другое слово"),
    "custom_word": ("Or enter your own noun", "Или введите существительное"),
    "use_word": ("Use word", "Выбрать"),
    "word_error": ("Enter a noun, up to 40 characters.", "Введите существительное до 40 символов."),
    "players": ("Your players", "Игроки"),
    "player1": ("Player 1", "Игрок 1"),
    "player2": ("Player 2", "Игрок 2"),
    "edit_names": ("Edit names", "Изменить имена"),
    "start_hint": ("Say the starting word aloud. Whoever thinks of the first association taps their button to begin.", "Произнесите начальное слово. Кто придумывает первую ассоциацию — нажимает свою кнопку."),
    "rules_title": ("How to play", "Как играть"),
    "rules": ("Take turns saying associated nouns. Tap your own panel to start thinking: it ends your opponent’s turn. When you return to the starting word, press the loop button: the current player wins immediately. You judge the associations together.", "По очереди называйте ассоциации-существительные. Нажмите свою панель, чтобы начать думать: ход соперника завершится. Вернувшись к начальному слову, нажмите кнопку возврата: текущий игрок сразу победит. Допустимость ассоциаций определяете вместе."),
    "pace_rules": ("There is no time limit. Turn times are recorded quietly for your game history.", "Лимита времени нет. Время каждого хода записывается в историю без таймеров на экране."),
    "tap_start": ("Tap to begin", "Нажмите, чтобы начать"),
    "tap_turn": ("Tap for your turn", "Нажмите для своего хода"),
    "thinking": ("Your turn", "Ваш ход"),
    "waiting": ("Waiting", "Ожидание"),
    "turns": ("turns", "ходов"),
    "completed": ("Completed turns", "Завершено ходов"),
    "total_time": ("Game time", "Время игры"),
    "turn_number": ("Turn", "Ход"),
    "average": ("Avg / turn", "В среднем / ход"),
    "fast": ("Quick thinking", "Быстрый темп"),
    "steady": ("Finding the flow", "Ровный темп"),
    "slow": ("Take the leap", "Смелее с идеей"),
    "pause": ("Pause", "Пауза"),
    "resume": ("Resume", "Продолжить"),
    "paused": ("PAUSED", "ПАУЗА"),
    "claim": ("Back to the first word!", "Вернулись к первому слову!"),
    "cancel": ("Cancel", "Отмена"),
    "abandon": ("End game", "Завершить игру"),
    "abandon_title": ("Leave this game?", "Выйти из игры?"),
    "abandon_hint": ("This unfinished game will not be saved or affect scores.", "Незавершённая игра не сохранится и не повлияет на счёт."),
    "leave": ("Leave game", "Выйти"),
    "wins": ("wins", "побед"),
    "won": ("completed the loop!", "замыкает круг!"),
    "rematch": ("Play again", "Играть ещё"),
    "saved_result": ("Result saved on this device", "Результат сохранён на устройстве"),
    "scoreboard": ("The scoreboard", "Счёт побед"),
    "finished_games": ("finished games", "завершённых игр"),
    "no_games": ("Your first loop is ahead", "Первый круг ещё впереди"),
    "no_games_hint": ("Finish a game to see the winner, turn times and scores here.", "Завершите игру — здесь появятся победитель, время ходов и счёт."),
    "details": ("Game details", "Детали игры"),
    "winner": ("Winner", "Победитель"),
    "language": ("Language", "Язык"),
    "appearance": ("Appearance", "Оформление"),
    "system": ("Follow device", "Как на устройстве"),
    "light": ("Light", "Светлое"),
    "dark": ("Dark", "Тёмное"),
    "names_hint": ("Names save when you leave a field. Renaming a player keeps their score; past games retain the names used then.", "Имена сохраняются при выходе из поля. При переименовании счёт сохраняется, а в истории остаются прежние имена."),
    "name_length": ("Use 24 characters or fewer.", "Не более 24 символов."),
    "different_names": ("Choose different player names.", "Выберите разные имена игроков."),
    "names_locked": ("Finish or leave the current game before editing names.", "Завершите текущую игру перед изменением имён."),
    "local_data": ("Made for the same table", "Игра за одним столом"),
    "local_hint": ("No accounts. No connection needed. Settings and completed games stay on this device. An active game lasts until the app is restarted.", "Без аккаунта и интернета. Настройки и завершённые игры хранятся на этом устройстве. Текущая игра длится до перезапуска приложения."),
    "loading": ("Opening your loops…", "Загружаем игры…"),
    "load_error": ("Could not open saved games.", "Не удалось загрузить игры."),
    "save_error": ("Could not save. Please try again.", "Не удалось сохранить. Попробуйте ещё раз."),
    "retry": ("Try again", "Повторить"),
    "storage_warning": ("Your browser may clear local data. Keep important results separately.", "Браузер может очистить локальные данные. Сохраните важные результаты отдельно."),
    "last_turns": ("Turn-by-turn", "История ходов"),
    "not_found": ("This game could not be found.", "Игра не найдена."),
    "seconds": ("s", "с"),
}


def tr(language: str, key: str) -> str:
    if language == "kk":
        return COPY_KK.get(key, COPY.get(key, (key, key))[0])
    return COPY.get(key, (key, key))[1 if language == "ru" else 0]


def quantity(language: str, key: str, count: int) -> str:
    if language == "kk":
        return f"{count} {COPY_KK[key]}"
    forms = {
        "turns": (("turn", "turns"), ("ход", "хода", "ходов")),
        "wins": (("win", "wins"), ("победа", "победы", "побед")),
        "finished_games": (("finished game", "finished games"),
                           ("завершённая игра", "завершённые игры", "завершённых игр")),
    }
    en, ru = forms[key]
    if language == "ru":
        index = 2 if 11 <= count % 100 <= 14 else (0 if count % 10 == 1 else 1 if 2 <= count % 10 <= 4 else 2)
        return f"{count} {ru[index]}"
    return f"{count} {en[0 if count == 1 else 1]}"
