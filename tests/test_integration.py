
import json
import re

import pytest

from src.data_loader import load_all_data, validate_data
from src.graph_builder import build_graph
from src.graph_visualizer import (
    create_visualization,
    create_node_tooltip,
    create_edge_tooltip
)


@pytest.fixture(scope="module")
def datasets():
    return load_all_data()


@pytest.fixture(scope="module")
def graph(datasets):
    return build_graph(datasets)


def test_data_to_graph_pipeline(datasets, graph):

    validation = validate_data(datasets)

    assert validation["valid"]

    expected_nodes = (
        len(datasets["characters"])
        + len(datasets["locations"])
    )

    assert graph.number_of_nodes() == expected_nodes

    assert graph.number_of_edges() == len(
        datasets["relationships"]
    )


def test_node_attributes_preserved(datasets, graph):

    entities = (
        datasets["characters"]
        + datasets["locations"]
    )

    for entity in entities:

        node = graph.nodes[entity["id"]]

        assert node["name"] == entity["name"]

        assert (
            node["entity_type"]
            == entity["entity_type"]
        )


def test_relationship_attributes_preserved(datasets, graph):

    for relationship in datasets["relationships"]:

        source = relationship["source"]
        target = relationship["target"]
        edge_id = relationship["id"]

        assert graph.has_edge(
            source,
            target,
            key=edge_id
        )

        edge = graph[source][target][edge_id]

        assert (
            edge["relationship_type"]
            == relationship["relationship_type"]
        )

        assert edge["sources"] == relationship["sources"]


def test_node_tooltip(graph):

    for _, attributes in graph.nodes(data=True):

        tooltip = create_node_tooltip(attributes)

        assert attributes["name"] in tooltip
        assert "Entity type:" in tooltip
        assert "Literary sources:" in tooltip
        assert "<br>" not in tooltip
        assert "<b>" not in tooltip


def test_edge_tooltip(graph):

    for _, _, attributes in graph.edges(data=True):

        tooltip = create_edge_tooltip(attributes)

        assert attributes["relationship_type"] in tooltip
        assert "Sources:" in tooltip
        assert "Chapter:" in tooltip
        assert "Verification:" in tooltip
        assert "<br>" not in tooltip
        assert "<b>" not in tooltip


def test_html_visualization(graph, tmp_path):

    output_file = tmp_path / "test_graph.html"

    result = create_visualization(
        graph,
        output_file
    )

    assert result.exists()
    assert result.stat().st_size > 0

    content = result.read_text(encoding="utf-8")

    assert "<html" in content.lower()
    assert "new vis.Network(" in content

    # Extract embedded node data

    nodes_match = re.search(
        r"nodes\s*=\s*new\s+vis\.DataSet\s*\((.*?)\)\s*;",
        content,
        re.DOTALL
    )

    assert nodes_match is not None, (
        "Embedded node dataset not found"
    )

    nodes = json.loads(nodes_match.group(1))

    # Extract embedded edge data

    edges_match = re.search(
        r"edges\s*=\s*new\s+vis\.DataSet\s*\((.*?)\)\s*;",
        content,
        re.DOTALL
    )

    assert edges_match is not None, (
        "Embedded edge dataset not found"
    )

    edges = json.loads(edges_match.group(1))

    # Validate exported graph size

    assert len(nodes) == 75
    assert len(edges) == 183

    # Validate Unicode labels

    labels = {
        node["label"]
        for node in nodes
    }

    assert "Galadriel" in labels
    assert "Lothlórien" in labels

    # Validate all exported node IDs

    expected_node_ids = set(graph.nodes())

    exported_node_ids = {
        node["id"]
        for node in nodes
    }

    assert exported_node_ids == expected_node_ids

    # Validate all exported edge IDs

    expected_edge_ids = {
        edge_id
        for _, _, edge_id in graph.edges(keys=True)
    }

    exported_edge_ids = {
        edge["id"]
        for edge in edges
    }

    assert exported_edge_ids == expected_edge_ids

    # Validate edge endpoints

    for edge in edges:

        assert edge["from"] in exported_node_ids
        assert edge["to"] in exported_node_ids
