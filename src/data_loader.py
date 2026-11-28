import json
from pathlib import Path
from collections import Counter


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def load_json(filename):
    """Load a JSON dataset."""

    file_path = DATA_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError(
            f"Expected a list in {filename}"
        )

    return data


def load_all_data():
    """Load all project datasets."""

    return {
        "sources": load_json("sources.json"),
        "characters": load_json("characters.json"),
        "locations": load_json("locations.json"),
        "relationships": load_json("relationships.json"),
    }


def validate_data(data):
    """Validate dataset integrity."""

    errors = []

    sources = data["sources"]
    characters = data["characters"]
    locations = data["locations"]
    relationships = data["relationships"]

    nodes = characters + locations

    node_ids = {node["id"] for node in nodes}
    source_ids = {source["id"] for source in sources}

    # Check duplicate identifiers
    for name, records in [
        ("sources", sources),
        ("nodes", nodes),
        ("relationships", relationships),
    ]:
        counts = Counter(
            record["id"] for record in records
        )

        for record_id, count in counts.items():
            if count > 1:
                errors.append(
                    f"Duplicate ID in {name}: {record_id}"
                )

    # Check literary references
    for record in nodes + relationships:

        references = record.get("sources", [])

        if not references:
            errors.append(
                f"Missing source: {record['id']}"
            )

        for reference in references:
            if reference not in source_ids:
                errors.append(
                    f"Invalid source: {reference}"
                    f" in {record['id']}"
                )

    # Check relationship endpoints
    connected_nodes = set()

    for relationship in relationships:

        source = relationship["source"]
        target = relationship["target"]

        if source not in node_ids:
            errors.append(
                f"Invalid source node: {source}"
            )

        if target not in node_ids:
            errors.append(
                f"Invalid target node: {target}"
            )

        connected_nodes.update([source, target])

    isolated_nodes = sorted(
        node_ids - connected_nodes
    )

    return {
        "valid": len(errors) == 0,
        "errors": errors,
        "isolated_nodes": isolated_nodes,
        "total_sources": len(sources),
        "total_characters": len(characters),
        "total_locations": len(locations),
        "total_nodes": len(node_ids),
        "total_relationships": len(relationships),
    }


def print_report(report):
    """Display the validation report."""

    print("=" * 55)
    print("MIDDLE-EARTH KNOWLEDGE GRAPH")
    print("V1.0 - DATA VALIDATION REPORT")
    print("=" * 55)

    print(
        f"Literary sources: "
        f"{report['total_sources']}"
    )
    print(
        f"Characters: "
        f"{report['total_characters']}"
    )
    print(
        f"Locations: "
        f"{report['total_locations']}"
    )
    print(
        f"Total nodes: "
        f"{report['total_nodes']}"
    )
    print(
        f"Relationships: "
        f"{report['total_relationships']}"
    )
    print(
        f"Isolated nodes: "
        f"{len(report['isolated_nodes'])}"
    )
    print(
        f"Validation errors: "
        f"{len(report['errors'])}"
    )

    if report["isolated_nodes"]:
        print("\nIsolated node IDs:")

        for node_id in report["isolated_nodes"]:
            print(f"- {node_id}")

    if report["errors"]:
        print("\nErrors:")

        for error in report["errors"]:
            print(f"- {error}")

    print("-" * 55)

    if report["valid"]:
        print("DATA VALIDATION: PASS")
    else:
        print("DATA VALIDATION: FAIL")

    print("=" * 55)


if __name__ == "__main__":

    datasets = load_all_data()

    validation_report = validate_data(datasets)

    print_report(validation_report)

    if not validation_report["valid"]:
        raise SystemExit(1)