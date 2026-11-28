
import pytest

from src.data_loader import load_all_data, validate_data


@pytest.fixture(scope="module")
def datasets():
    return load_all_data()


def test_data_loading(datasets):
    assert isinstance(datasets, dict)


def test_required_datasets(datasets):
    required = {
        "characters",
        "locations",
        "relationships",
        "sources"
    }

    assert required.issubset(datasets.keys())


def test_character_count(datasets):
    assert len(datasets["characters"]) == 50


def test_location_count(datasets):
    assert len(datasets["locations"]) == 25


def test_relationship_count(datasets):
    assert len(datasets["relationships"]) == 183


def test_literary_source_count(datasets):
    assert len(datasets["sources"]) == 4


def test_unique_entity_ids(datasets):
    entities = (
        datasets["characters"]
        + datasets["locations"]
    )

    ids = [entity["id"] for entity in entities]

    assert len(ids) == len(set(ids))


def test_unique_relationship_ids(datasets):
    ids = [
        relationship["id"]
        for relationship in datasets["relationships"]
    ]

    assert len(ids) == len(set(ids))


def test_relationship_endpoints(datasets):
    entity_ids = {
        entity["id"]
        for entity in (
            datasets["characters"]
            + datasets["locations"]
        )
    }

    for relationship in datasets["relationships"]:
        assert relationship["source"] in entity_ids
        assert relationship["target"] in entity_ids


def test_literary_source_references(datasets):
    source_ids = {
        source["id"]
        for source in datasets["sources"]
    }

    records = (
        datasets["characters"]
        + datasets["locations"]
        + datasets["relationships"]
    )

    for record in records:
        assert record["sources"]

        for source_id in record["sources"]:
            assert source_id in source_ids


def test_relationship_types(datasets):
    types = {
        relationship["relationship_type"]
        for relationship in datasets["relationships"]
    }

    assert len(types) == 24


def test_data_validation(datasets):
    result = validate_data(datasets)

    assert result["valid"] is True
    assert len(result["errors"]) == 0
