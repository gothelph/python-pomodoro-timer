"""Один рабочий интервал и перерыв в терминале."""

import argparse
import math
import time


def positive_minutes(value: str) -> float:
    try:
        minutes = float(value.replace(",", "."))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Введите число минут") from exc
    if not math.isfinite(minutes) or not 0 < minutes <= 1440:
        raise argparse.ArgumentTypeError("Введите число минут больше 0 и не больше 1440")
    return minutes


def countdown(label: str, minutes: float) -> None:
    deadline = time.monotonic() + minutes * 60
    while True:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            break
        whole_minutes, seconds = divmod(math.ceil(remaining), 60)
        print(f"\r{label}  {whole_minutes:02d}:{seconds:02d}", end="", flush=True)
        time.sleep(min(1, remaining))
    print(f"\r{label} завершён.     ")


def main() -> None:
    parser = argparse.ArgumentParser(description="Таймер Pomodoro")
    parser.add_argument("--work", type=positive_minutes, default=25, help="рабочий интервал в минутах")
    parser.add_argument("--rest", type=positive_minutes, default=5, help="перерыв в минутах")
    args = parser.parse_args()
    try:
        countdown("Рабочий интервал", args.work)
        countdown("Перерыв", args.rest)
    except KeyboardInterrupt:
        print("\nТаймер остановлен.")
        raise SystemExit(130)


if __name__ == "__main__":
    main()
