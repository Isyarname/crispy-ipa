"""Пример проверки потокенной транскрипции (transcribe_tokens)."""
from __future__ import annotations

from pathlib import Path
import sys

from crispy_ipa import Transcriber, is_word_token

# Принудительно включаем UTF-8 для Windows, чтобы эмодзи и символы IPA работали корректно
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")


EXAMPLES_DIR = Path(__file__).parent
TEXT_PATH = EXAMPLES_DIR / "text.txt"
OUTPUT_PATH = EXAMPLES_DIR / "output_tokens.txt"


def run_tokens_check() -> None:
    if not TEXT_PATH.exists():
        print(f"❌ Файл не найден: {TEXT_PATH}")
        return

    raw_text = TEXT_PATH.read_text(encoding="utf-8")

    t = Transcriber(custom_vocabulary={
        "nginx": "ˈɛndʒɪnˈɛks",
        "ChatGPT": "ˈtʃætˈdʒiˈpiˈti",
    })
    print(f"📦 Создан: {t}\n")

    tokens = t.transcribe_tokens(raw_text)
    print(f"🔍 Всего токенов: {len(tokens)}\n")

    lines: list[str] = []
    for token, ipa in tokens:
        # Используем repr(), чтобы пробелы и переносы строк были наглядно видны
        kind = "СЛОВО" if is_word_token(token) else "РАЗД."
        line = f"[{kind}] {token!r:15} -> {ipa!r}"
        print(line)
        lines.append(line)

    # Проверяем, что склейка обратно совпадает с обычным transcribe()
    reconstructed = "".join(ipa for _, ipa in tokens)
    expected = t.transcribe(raw_text)

    print("\n✅ Проверка консистентности с transcribe():", "ОК" if reconstructed == expected else "ОШИБКА!")

    OUTPUT_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"💾 Лог токенов сохранен в: {OUTPUT_PATH}")


if __name__ == "__main__":
    run_tokens_check()
