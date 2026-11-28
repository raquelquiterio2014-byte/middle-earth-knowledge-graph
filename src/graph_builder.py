import json
from pathlib import Path
from collections import Counter

import networkx as nx

from src.data_loader import load_all_data, validate_data


BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "outputs"


def build_graph(data):
    """Build the Middle-earth knowledge graph."""

    report = validate_data(data)

    if not report["valid"]:
        raise ValueError(
            "Cannot build graph: invalid datasets."
        )

    graph = nx.MultiDiGraph()

    graph.graph["name"] = "Middle-earth Knowledge Graph"
    graph.graph["version"] = "1.0"

    # Add character nodes
    for character in data["characters"]:

        attributes = character.copy()
        node_id = attributes.pop("id")

        graph.add_node(node_id, **attributes)

    # Add location nodes
    for location in data["locations"]:

        attributes = location.copy()
        node_id = attributes.pop("id")

        graph.add_node(node_id, **attributes)

    # Add relationship edges
    for relationship in data["relationships"]:

        attributes = relationship.copy()

        edge_id = attributes.pop("id")
        source = attributes.pop("source")
        target = attributes.pop("target")

        graph.add_edge(
            source,
            target,
            key=edge_id,
            **attributes
        )

    return graph


def get_graph_statistics(graph):
    """Calculate basic graph statistics."""

    node_types = Counter(
        attributes.get("entity_type", "Unknown")
        for _, attributes in graph.nodes(data=True)
    )

    relationship_types = Counter(
        attributes.get("relationship_type", "Unknown")
        for _, _, attributes in graph.edges(data=True)
    )

    statistics = {
        "total_nodes": graph.number_of_nodes(),
        "total_edges": graph.number_of_edges(),
        "directed": graph.is_directed(),
        "multigraph": graph.is_multigraph(),
        "density": nx.density(graph),
        "isolated_nodes": list(nx.isolates(graph)),
        "weakly_connected_components":
            nx.number_weakly_connected_components(graph),
        "node_types": dict(node_types),
        "relationship_types": dict(relationship_types),
    }

    return statistics


def export_graph(graph):
    """Export the graph to JSON format."""

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    output_file = OUTPUT_DIR / "middle_earth_graph.json"

    graph_data = nx.node_link_data(
        graph,
        edges="edges"
    )

    with open(
        output_file,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            graph_data,
            file,
            indent=4,
            ensure_ascii=False
        )

    return output_file


def export_statistics(statistics):
    """Export graph statistics to JSON."""

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    output_file = OUTPUT_DIR / "graph_statistics.json"

    with open(
        output_file,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            statistics,
            file,
            indent=4,
            ensure_ascii=False
        )

    return output_file


def print_graph_report(statistics):
    """Display graph statistics."""

    print("=" * 55)
    print("MIDDLE-EARTH KNOWLEDGE GRAPH")
    print("V1.0 - GRAPH BUILD REPORT")
    print("=" * 55)

    print(
        f"Total nodes: "
        f"{statistics['total_nodes']}"
    )

    print(
        f"Total edges: "
        f"{statistics['total_edges']}"
    )

    print(
        f"Directed graph: "
        f"{statistics['directed']}"
    )

    print(
        f"Multigraph: "
        f"{statistics['multigraph']}"
    )

    print(
        f"Graph density: "
        f"{statistics['density']:.4f}"
    )

    print(
        f"Isolated nodes: "
        f"{len(statistics['isolated_nodes'])}"
    )

    print(
        f"Weakly connected components: "
        f"{statistics['weakly_connected_components']}"
    )

    print("\nNODE TYPES")

    for name, count in sorted(
        statistics["node_types"].items()
    ):
        print(f"{name}: {count}")

    print("\nRELATIONSHIP TYPES")

    for name, count in sorted(
        statistics["relationship_types"].items()
    ):
        print(f"{name}: {count}")

    print("-" * 55)
    print("GRAPH BUILD: SUCCESS")
    print("=" * 55)


if __name__ == "__main__":

    datasets = load_all_data()

    graph = build_graph(datasets)

    statistics = get_graph_statistics(graph)

    print_graph_report(statistics)

    graph_file = export_graph(graph)

    statistics_file = export_statistics(statistics)

    print(f"\nGraph exported to: {graph_file}")

    print(f"Statistics exported to: {statistics_file}")