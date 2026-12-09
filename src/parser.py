"""Чтение карточек с YAML в начале Markdown-файла."""
from pathlib import Path

import frontmatter
import yaml


FIELDS = """name scientific_name animal_group habitat range diet iucn_status
status_checked tags source source_url""".split()


def load_articles(articles_dir):
    """Вернуть список словарей с полями карточки, текстом body и путём path."""
    root = Path(articles_dir)
    if not root.is_dir():
        raise FileNotFoundError(f"Папка карточек не найдена: {root}")
    articles = []
    for path in sorted(root.rglob("*.md")):
        text = path.read_text(encoding="utf-8-sig")
        lines = text.splitlines()
        if not lines or lines[0].strip() != "---" or "---" not in lines[1:]:
            raise ValueError(f"{path}: отсутствует разделитель YAML")
        try:
            article = frontmatter.loads(text)
        except (yaml.YAMLError, ValueError, TypeError) as exc:
            raise ValueError(f"{path}: ошибка YAML: {exc}") from exc
        data = article.metadata
        if not article.content.strip():
            raise ValueError(f"{path}: пустой текст карточки")
        for field in FIELDS:
            if not data.get(field):
                raise ValueError(f"{path}: отсутствует значение {field}")
            if field not in ("tags", "status_checked") and not isinstance(data[field], str):
                raise ValueError(f"{path}: поле {field} должно быть строкой")
        if not isinstance(data["tags"], list) or not all(isinstance(t, str) for t in data["tags"]):
            raise ValueError(f"{path}: tags должен быть списком строк")
        data["status_checked"] = str(data["status_checked"])
        data["body"] = article.content.strip()
        data["path"] = str(path)
        articles.append(data)
    return articles
