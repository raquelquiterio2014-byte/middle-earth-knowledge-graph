
import json
from pathlib import Path

from pyvis.network import Network

from src.data_loader import load_all_data
from src.graph_builder import build_graph


BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "outputs"


NODE_COLORS = {
    "Hobbit": "#8BC34A",
    "Dwarf": "#CD853F",
    "Elf": "#00BCD4",
    "Man": "#6495ED",
    "Maia": "#FFD700",
    "Half-elf": "#9C89B8",
    "Dragon": "#E53935",
    "Orc": "#795548",
    "Ent": "#558B2F",
    "Location": "#388E3C",
    "Unknown": "#9E9E9E"
}


def format_value(value, default="Not specified"):

    if isinstance(value, (list, tuple, set)):
        return ", ".join(map(str, value)) if value else default

    if value is None or not str(value).strip():
        return default

    return str(value)


def get_node_color(attributes):

    if attributes.get("entity_type") == "Location":
        return NODE_COLORS["Location"]

    return NODE_COLORS.get(
        attributes.get("race", "Unknown"),
        NODE_COLORS["Unknown"]
    )


def create_node_tooltip(attributes):

    name = format_value(attributes.get("name"))

    entity_type = format_value(
        attributes.get("entity_type")
    )

    category = format_value(
        attributes.get(
            "race",
            attributes.get("location_type")
        )
    )

    aliases = format_value(
        attributes.get("aliases"),
        "None registered"
    )

    description = format_value(
        attributes.get("description")
    )

    sources = format_value(
        attributes.get("sources")
    )

    return (
        f"{name}\n"
        f"Entity type: {entity_type}\n"
        f"Category: {category}\n"
        f"Aliases: {aliases}\n"
        f"Description: {description}\n"
        f"Literary sources: {sources}"
    )


def create_edge_tooltip(attributes):

    relationship = format_value(
        attributes.get("relationship_type")
    )

    sources = format_value(
        attributes.get("sources")
    )

    chapter = format_value(
        attributes.get("chapter")
    )

    verification = format_value(
        attributes.get("verification_status")
    ).replace("_", " ").capitalize()

    return (
        f"Relationship: {relationship}\n"
        f"Sources: {sources}\n"
        f"Chapter: {chapter}\n"
        f"Verification: {verification}"
    )


def create_visualization(graph, output_file=None):

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    if output_file is None:
        output_file = (
            OUTPUT_DIR / "middle_earth_graph.html"
        )

    output_file = Path(output_file)

    output_file.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    network = Network(
        height="850px",
        width="100%",
        bgcolor="#101B18",
        font_color="#FFFFFF",
        directed=True,
        cdn_resources="in_line"
    )

    # Add graph nodes

    for node_id, attributes in graph.nodes(data=True):

        name = attributes.get("name", node_id)

        entity_type = attributes.get(
            "entity_type",
            "Unknown"
        )

        shape = (
            "diamond"
            if entity_type == "Location"
            else "dot"
        )

        size = min(
            38,
            15 + graph.degree(node_id) * 1.2
        )

        network.add_node(
            node_id,
            label=name,
            title=create_node_tooltip(attributes),
            color=get_node_color(attributes),
            shape=shape,
            size=size
        )

        network.nodes[-1]["font"] = {
            "size": 24,
            "color": "#FFFFFF",
            "face": "Arial",
            "strokeWidth": 2,
            "strokeColor": "#101B18"
        }

    # Add directed relationships

    for source, target, edge_id, attributes in graph.edges(
        keys=True,
        data=True
    ):

        network.add_edge(
            source,
            target,
            id=edge_id,
            title=create_edge_tooltip(attributes),
            color="#A3B5A8",
            arrows="to",
            width=1.5
        )

    # Visualization configuration

    options = {
        "layout": {
            "randomSeed": 42,
            "improvedLayout": True
        },

        "nodes": {
            "borderWidth": 1,
            "borderWidthSelected": 3,
            "font": {
                "size": 24,
                "color": "#FFFFFF",
                "face": "Arial",
                "strokeWidth": 2,
                "strokeColor": "#101B18"
            },
            "scaling": {
                "label": {
                    "enabled": False,
                    "drawThreshold": 0,
                    "maxVisible": 40
                }
            }
        },

        "edges": {
            "smooth": {
                "enabled": True,
                "type": "dynamic"
            },
            "arrows": {
                "to": {
                    "enabled": True,
                    "scaleFactor": 0.6
                }
            },
            "color": {
                "color": "#A3B5A8",
                "highlight": "#FFFFFF",
                "hover": "#FFD700",
                "opacity": 0.65,
                "inherit": False
            },
            "selectionWidth": 2,
            "hoverWidth": 2
        },

        "interaction": {
            "hover": True,
            "navigationButtons": True,
            "keyboard": True,
            "dragNodes": True,
            "dragView": True,
            "zoomView": True,
            "selectConnectedEdges": True,
            "tooltipDelay": 200
        },

        "physics": {
            "enabled": True,
            "solver": "barnesHut",
            "barnesHut": {
                "gravitationalConstant": -8000,
                "centralGravity": 0.15,
                "springLength": 220,
                "springConstant": 0.025,
                "damping": 0.4,
                "avoidOverlap": 1
            },
            "stabilization": {
                "enabled": True,
                "iterations": 1000,
                "fit": True
            }
        }
    }

    network.set_options(
        json.dumps(options)
    )

    html_content = network.generate_html(
        notebook=False
    )

    # Improve plain-text tooltip presentation

    tooltip_style = """
    <style>
    div.vis-tooltip {
        white-space: pre-line !important;
        overflow-wrap: anywhere;
        max-width: 420px;
        background-color: #172C20 !important;
        color: #F4F1E8 !important;
        border: 1px solid #D4AF37 !important;
        border-radius: 8px !important;
        padding: 12px !important;
        font-family: Arial, sans-serif !important;
        font-size: 13px !important;
        line-height: 1.6 !important;
        box-shadow: 0 4px 12px rgba(0,0,0,0.4);
    }
    </style>
    """

    html_content = html_content.replace(
        "</head>",
        tooltip_style + "</head>",
        1
    )

    output_file.write_text(
        html_content,
        encoding="utf-8"
    )

    return output_file


def print_visualization_report(graph, output_file):

    print("=" * 55)
    print("MIDDLE-EARTH KNOWLEDGE GRAPH")
    print("V1.0 - VISUALIZATION REPORT")
    print("=" * 55)

    print(f"Total nodes: {graph.number_of_nodes()}")
    print(f"Total edges: {graph.number_of_edges()}")
    print("Directed graph:", graph.is_directed())
    print("Multigraph:", graph.is_multigraph())
    print("Encoding: UTF-8")
    print("Layout: Barnes-Hut")
    print("Tooltip format: Plain text")
    print("Interactive navigation: Enabled")

    print("-" * 55)
    print("VISUALIZATION: SUCCESS")
    print("=" * 55)

    print(f"\nHTML exported to: {output_file}")


if __name__ == "__main__":

    datasets = load_all_data()

    graph = build_graph(datasets)

    output_file = create_visualization(graph)

    print_visualization_report(
        graph,
        output_file
    )
