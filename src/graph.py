"""Двудольный граф: узел признака связан с видами, обладающими этим признаком."""
import networkx as nx


FILTERS = ("animal_group", "habitat", "range", "diet", "iucn_status", "tags")


def normalize(value):
    return " ".join(value.casefold().replace("ё", "е").split())


class AnimalGraph:
    def __init__(self, articles):
        self.articles = {}
        self.graph = nx.Graph()
        for card in articles:
            species = card["scientific_name"]
            if species in self.articles:
                raise ValueError(f"Повтор научного названия: {species}")
            self.articles[species] = card
            for field in FILTERS:
                values = card[field] if field == "tags" else [card[field]]
                for value in values:
                    full = normalize(value)
                    self.graph.add_edge(species, (field, full))
                    # Например, «Азия (Китай)» доступна и по общему региону «Азия».
                    base = full.partition("(")[0].strip()
                    self.graph.add_edge(species, (field, base))

    def find(self, **filters):
        """Пересечение признаков. Без фильтров вернуть все карточки."""
        matches = set(self.articles)
        for field, value in filters.items():
            if field not in FILTERS:
                raise ValueError(f"Неизвестный фильтр: {field}")
            node = (field, normalize(value))
            if node not in self.graph:
                return []
            matches.intersection_update(self.graph.neighbors(node))
        return sorted((self.articles[key] for key in matches), key=lambda card: card["name"])


def build_graph(articles):
    return AnimalGraph(articles)
