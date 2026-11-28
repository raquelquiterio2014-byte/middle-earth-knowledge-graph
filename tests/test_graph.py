
import networkx as nx
import pytest

from src.data_loader import load_all_data
from src.graph_builder import build_graph, get_graph_statistics


@pytest.fixture(scope="module")
def graph():
    return build_graph(load_all_data())


def test_graph_class(graph):
    assert isinstance(graph, nx.MultiDiGraph)


def test_directed_graph(graph):
    assert graph.is_directed()


def test_multigraph(graph):
    assert graph.is_multigraph()


def test_node_count(graph):
    assert graph.number_of_nodes() == 75


def test_edge_count(graph):
    assert graph.number_of_edges() == 183


def test_no_isolated_nodes(graph):
    assert nx.number_of_isolates(graph) == 0


def test_weak_connectivity(graph):
    assert nx.is_weakly_connected(graph)


def test_connected_components(graph):
    assert nx.number_weakly_connected_components(graph) == 1


def test_graph_density(graph):
    assert nx.density(graph) == pytest.approx(
        183 / (75 * 74)
    )


def test_character_nodes(graph):
    characters = [
        node
        for node, attributes in graph.nodes(data=True)
        if attributes.get("entity_type") == "Character"
    ]

    assert len(characters) == 50


def test_location_nodes(graph):
    locations = [
        node
        for node, attributes in graph.nodes(data=True)
        if attributes.get("entity_type") == "Location"
    ]

    assert len(locations) == 25


def test_galadriel_relationships(graph):
    node_id = next(
        node
        for node, attributes in graph.nodes(data=True)
        if attributes.get("name") == "Galadriel"
    )

    assert graph.degree(node_id) == 4


def test_lothlorien_relationships(graph):
    node_id = next(
        node
        for node, attributes in graph.nodes(data=True)
        if attributes.get("name") == "Lothlórien"
    )

    assert graph.degree(node_id) == 10


def test_graph_statistics(graph):
    statistics = get_graph_statistics(graph)

    assert statistics["total_nodes"] == 75
    assert statistics["total_edges"] == 183
    assert statistics["weakly_connected_components"] == 1
