import time

from knowledge_engine.index_entry import IndexEntry
from knowledge_engine.knowledge_api import KnowledgeAPI
from knowledge_engine.search_query import SearchQuery


def create_entry(
    entry_id: str,
    brand: str = "Shure",
    model: str = "SM58",
    category: str = "Microfone",
    application: str = "Vocal",
    tags: list[str] | None = None,
) -> IndexEntry:
    return IndexEntry(
        entry_id=entry_id,
        brand=brand,
        model=model,
        category=category,
        application=application,
        tags=tags or ["dynamic", "vocal"],
        attributes={},
    )


def create_large_dataset(size: int = 1000) -> list[IndexEntry]:
    entries: list[IndexEntry] = []

    for i in range(size):
        entries.append(
            create_entry(
                entry_id=str(i),
                brand=f"Brand{i % 20}",
                model=f"Model{i}",
                category=f"Category{i % 10}",
                application=f"Application{i % 5}",
                tags=[
                    f"tag{i % 15}",
                    f"tag{i % 8}",
                ],
            )
        )

    return entries


def create_api(size: int = 1000) -> KnowledgeAPI:
    api = KnowledgeAPI()
    api.load(create_large_dataset(size))
    return api


def test_repeated_find_performance():
    api = create_api()

    start = time.perf_counter()

    for _ in range(1000):
        api.find("brand1")

    elapsed = time.perf_counter() - start

    assert elapsed < 1.0


def test_repeated_search_performance():
    api = create_api()

    query = SearchQuery(brand="Brand1")

    start = time.perf_counter()

    for _ in range(1000):
        api.search(query)

    elapsed = time.perf_counter() - start

    assert elapsed < 1.0


def test_cache_remains_stable():
    api = create_api()

    initial_size = api.size()

    for _ in range(500):
        api.find("Brand1")
        api.search(SearchQuery(category="Category1"))

    assert api.size() == initial_size


def test_statistics_remain_consistent():
    api = create_api()

    initial = api.statistics()

    for _ in range(250):
        api.find("Brand5")
        api.search(SearchQuery(tag="tag1"))

    final = api.statistics()

    assert final["entry_count"] == initial["entry_count"]
    assert final["brand_count"] == initial["brand_count"]
    assert final["model_count"] == initial["model_count"]
    assert final["category_count"] == initial["category_count"]
    assert final["application_count"] == initial["application_count"]
    assert final["tag_count"] == initial["tag_count"]


def test_repeated_get_does_not_change_state():
    api = create_api()

    initial = api.statistics()

    for _ in range(1000):
        assert api.get("100") is not None

    final = api.statistics()

    assert final["entry_count"] == initial["entry_count"]
    assert final["brand_count"] == initial["brand_count"]


def test_repeated_listing_performance():
    api = create_api()

    start = time.perf_counter()

    for _ in range(1000):
        api.list_brands()
        api.list_models()
        api.list_categories()
        api.list_applications()
        api.list_tags()

    elapsed = time.perf_counter() - start

    assert elapsed < 1.0


