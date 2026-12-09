"""Запустить из PyCharm или командой python demo.py."""
from pathlib import Path

from src.graph import build_graph
from src.parser import load_articles


def main():
    cards = load_articles(Path(__file__).resolve().parent / "articles")
    graph = build_graph(cards)
    print(f"Всего карточек: {len(cards)}")
    print("Виды:", ", ".join(sorted(card["name"] for card in cards)))
    examples = [
        ("Травоядные", {"diet": "растительная пища"}),
        ("Все виды со статусом EN", {"iucn_status": "EN"}),
        ("Все птицы", {"animal_group": "птица"}),
        ("Травоядные Африки", {"range": "Африка", "diet": "растительная пища"}),
        ("Птицы со статусом EN", {"animal_group": "птица", "iucn_status": "EN"}),
        ("Млекопитающие саванны", {"animal_group": "млекопитающее", "habitat": "саванна"}),
    ]
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--expect", type=int, help="Ожидаемое число карточек")
    expected = parser.parse_args().expect
    if expected is not None and expected != len(cards):
        raise SystemExit(f"Ожидалось {expected}, найдено {len(cards)}.")
    for title, filters in examples:
        print(f"\n{title}")
        for card in graph.find(**filters):
            print(f"  {card['name']} — {card['source_url']}")


if __name__ == "__main__":
    main()
