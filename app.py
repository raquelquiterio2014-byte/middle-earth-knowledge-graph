
from pathlib import Path

import networkx as nx
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

from src.data_loader import load_all_data, validate_data
from src.graph_builder import build_graph, get_graph_statistics
from src.graph_visualizer import create_visualization
from src.theme import apply_theme


# ======================================================
# APPLICATION CONFIGURATION
# ======================================================

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
GRAPH_FILE = OUTPUT_DIR / "middle_earth_graph.html"

APP_VERSION = "V1.0"

st.set_page_config(
    page_title="Middle-earth Knowledge Graph",
    page_icon="🌳",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ======================================================
# VISUAL THEME
# ======================================================

apply_theme()


# ======================================================
# DATA LOADING AND VALIDATION
# ======================================================

def load_project():

    datasets = load_all_data()
    validation = validate_data(datasets)

    if not validation["valid"]:
        raise ValueError(
            f"Data validation failed: {validation['errors']}"
        )

    graph = build_graph(datasets)
    statistics = get_graph_statistics(graph)

    return datasets, graph, statistics


try:

    datasets, graph, statistics = load_project()

except Exception as error:

    st.error(
        f"Unable to load the knowledge graph: {error}"
    )

    st.stop()


characters = pd.DataFrame(datasets["characters"])
locations = pd.DataFrame(datasets["locations"])
relationships = pd.DataFrame(datasets["relationships"])
sources = pd.DataFrame(datasets["sources"])


# ======================================================
# VERIFICATION STATUS
# ======================================================

STATUS_LABELS = {
    "pending_literary_review": "Pending literary review",
    "verified": "Verified",
    "literary_verified": "Literary verified",
    "rejected": "Rejected",
    "requires_correction": "Requires correction"
}


pending_count = int(
    (
        relationships["verification_status"]
        == "pending_literary_review"
    ).sum()
)


# ======================================================
# HELPER FUNCTIONS
# ======================================================

def get_entity_name(entity_id):

    if entity_id in graph:

        return graph.nodes[entity_id].get(
            "name",
            entity_id
        )

    return str(entity_id)


def format_values(value, empty_label="Not applicable"):

    if isinstance(value, (list, tuple, set)):

        items = [
            str(item)
            for item in value
            if item is not None and str(item).strip()
        ]

        return ", ".join(items) if items else empty_label

    if value is None:

        return empty_label

    if pd.api.types.is_scalar(value) and pd.isna(value):

        return empty_label

    text = str(value).strip()

    if not text:

        return empty_label

    return text


def format_status(value):

    status = format_values(
        value,
        empty_label="Not specified"
    )

    return STATUS_LABELS.get(
        status,
        status.replace("_", " ").capitalize()
    )


def display_table(dataframe, columns):

    available = [
        column
        for column in columns
        if column in dataframe.columns
    ]

    if not available:

        st.info("No data available.")
        return

    table = dataframe[available].copy()

    for column in table.columns:

        if column == "verification_status":

            table[column] = table[column].map(
                format_status
            )

        elif column == "aliases":

            table[column] = table[column].map(
                lambda value: format_values(
                    value,
                    "None registered"
                )
            )

        else:

            table[column] = table[column].map(
                format_values
            )

    table.columns = [
        column.replace("_", " ").title()
        for column in table.columns
    ]

    st.dataframe(
        table,
        width="stretch",
        hide_index=True
    )


def display_entity_relationships(entity_id):

    records = []

    for source, target, attributes in graph.edges(data=True):

        if source == entity_id or target == entity_id:

            records.append({

                "Source": get_entity_name(source),

                "Relationship": attributes.get(
                    "relationship_type",
                    "Not specified"
                ),

                "Target": get_entity_name(target),

                "Literary Sources": format_values(
                    attributes.get("sources", [])
                ),

                "Chapter": format_values(
                    attributes.get("chapter")
                ),

                "Verification": format_status(
                    attributes.get("verification_status")
                )

            })

    st.metric(
        "Connected Relationships",
        len(records)
    )

    if records:

        st.dataframe(
            pd.DataFrame(records),
            width="stretch",
            hide_index=True
        )

    else:

        st.info("No relationships found.")


def search_entities(dataframe, search):

    search = search.strip().casefold()

    if not search:

        return dataframe.copy()

    name_matches = (
        dataframe["name"]
        .fillna("")
        .astype(str)
        .str.casefold()
        .str.contains(
            search,
            regex=False,
            na=False
        )
    )

    if "aliases" in dataframe.columns:

        alias_matches = dataframe["aliases"].map(
            lambda values: search in format_values(
                values,
                empty_label=""
            ).casefold()
        )

        return dataframe[
            name_matches | alias_matches
        ].copy()

    return dataframe[name_matches].copy()


# ======================================================
# SIDEBAR
# ======================================================

with st.sidebar:

    st.title("🌳 Middle-earth")

    st.markdown(
        f"**Knowledge Graph — {APP_VERSION}**"
    )

    st.divider()

    page = st.radio(

        "Navigation",

        [
            "Overview",
            "Knowledge Graph",
            "Characters Explorer",
            "Locations Explorer",
            "Literary Sources"
        ]

    )

    st.divider()

    st.subheader("Project Status")

    st.success("Structural validation: PASS")

    st.metric(
        "Total Nodes",
        graph.number_of_nodes()
    )

    st.metric(
        "Total Relationships",
        graph.number_of_edges()
    )

    if pending_count > 0:

        st.caption(
            f"Literary review: "
            f"{pending_count} pending relationships"
        )

    else:

        st.caption(
            "No relationships marked as pending review."
        )

    st.divider()

    st.caption(
        "An educational fan-made project inspired by "
        "the literary universe of J. R. R. Tolkien."
    )


# ======================================================
# PAGE 1 - OVERVIEW
# ======================================================

if page == "Overview":

    st.title("Middle-earth Knowledge Graph")

    st.markdown(
        """
        <p class="project-subtitle">
        Exploring characters, locations and literary
        relationships through graph technology.
        </p>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Characters",
        len(characters)
    )

    col2.metric(
        "Locations",
        len(locations)
    )

    col3.metric(
        "Total Nodes",
        graph.number_of_nodes()
    )

    col4.metric(
        "Relationships",
        graph.number_of_edges()
    )

    col5, col6, col7, col8 = st.columns(4)

    col5.metric(
        "Relationship Types",
        relationships["relationship_type"].nunique()
    )

    col6.metric(
        "Literary Sources",
        len(sources)
    )

    col7.metric(
        "Connected Components",
        nx.number_weakly_connected_components(graph)
    )

    col8.metric(
        "Isolated Nodes",
        nx.number_of_isolates(graph)
    )

    st.divider()

    st.subheader("Graph Architecture")

    architecture = pd.DataFrame({

        "Property": [

            "Graph Type",
            "Directed",
            "Multigraph",
            "Graph Density",
            "Weakly Connected Components",
            "Isolated Nodes"

        ],

        "Value": [

            type(graph).__name__,
            str(graph.is_directed()),
            str(graph.is_multigraph()),
            f"{nx.density(graph):.4f}",
            str(
                nx.number_weakly_connected_components(graph)
            ),
            str(nx.number_of_isolates(graph))

        ]

    })

    st.dataframe(
        architecture,
        hide_index=True,
        width="stretch"
    )

    st.divider()

    left, right = st.columns(2)

    with left:

        st.subheader("Entity Distribution")

        entity_distribution = pd.DataFrame({

            "Entity": [
                "Characters",
                "Locations"
            ],

            "Count": [
                len(characters),
                len(locations)
            ]

        })

        st.bar_chart(

            entity_distribution.set_index("Entity"),

            color="#D4AF37"

        )

    with right:

        st.subheader("Relationship Distribution")

        relationship_distribution = (

            relationships["relationship_type"]

            .value_counts()

            .rename_axis("Relationship")

            .reset_index(name="Count")

        )

        st.bar_chart(

            relationship_distribution.set_index(
                "Relationship"
            ),

            color="#8BC34A",

            horizontal=True

        )

    st.divider()

    st.subheader("Most Connected Entities")

    degree_records = [

        {

            "Entity": get_entity_name(node),

            "Degree": degree

        }

        for node, degree in graph.degree()

    ]

    degree_table = (

        pd.DataFrame(degree_records)

        .sort_values(
            "Degree",
            ascending=False
        )

        .head(10)

    )

    st.dataframe(

        degree_table,

        hide_index=True,

        width="stretch"

    )

    st.info(

        "Node degree represents the number of incoming "
        "and outgoing edges. It does not necessarily "
        "represent narrative importance."

    )


# ======================================================
# PAGE 2 - KNOWLEDGE GRAPH
# ======================================================

elif page == "Knowledge Graph":

    st.title("Interactive Knowledge Graph")

    st.write(

        "Explore the connections between characters "
        "and locations in Middle-earth."

    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Nodes",
        graph.number_of_nodes()
    )

    col2.metric(
        "Edges",
        graph.number_of_edges()
    )

    col3.metric(

        "Components",

        nx.number_weakly_connected_components(graph)

    )

    regenerate = st.button(
        "Regenerate Knowledge Graph"
    )

    graph_ready = GRAPH_FILE.exists()

    if regenerate or not graph_ready:

        try:

            with st.spinner(
                "Generating knowledge graph..."
            ):

                create_visualization(
                    graph,
                    GRAPH_FILE
                )

            graph_ready = GRAPH_FILE.exists()

            if graph_ready:

                st.success(
                    "Knowledge graph generated successfully."
                )

        except Exception as error:

            graph_ready = False

            st.error(
                f"Visualization error: {error}"
            )

    if graph_ready:

        try:

            html_content = GRAPH_FILE.read_text(
                encoding="utf-8"
            )

            components.html(

                html_content,

                height=900,

                scrolling=True

            )

            st.download_button(

                label="Download Interactive Graph",

                data=html_content.encode("utf-8"),

                file_name="middle_earth_graph.html",

                mime="text/html"

            )

        except Exception as error:

            st.error(
                f"Unable to display graph: {error}"
            )

    st.divider()

    st.subheader("Navigation Instructions")

    st.markdown(

        """
        - Scroll to zoom in or out.
        - Drag nodes to reposition them.
        - Hover over nodes to display entity information.
        - Hover over edges to display relationship details.
        - Use the navigation controls to move around the graph.
        """

    )

    st.caption(

        "The graph layout represents semantic connections, "
        "not geographical coordinates."

    )


# ======================================================
# PAGE 3 - CHARACTERS EXPLORER
# ======================================================

elif page == "Characters Explorer":

    st.title("Characters Explorer")

    st.write(

        "Search and explore the characters represented "
        "in the knowledge graph."

    )

    search = st.text_input(

        "Search character by name or alias",

        placeholder="Example: Galadriel, Frodo or Sam"

    )

    races = sorted(

        characters["race"]

        .dropna()

        .unique()

        .tolist()

    )

    selected_race = st.selectbox(

        "Filter by race",

        ["All"] + races

    )

    filtered = search_entities(
        characters,
        search
    )

    if selected_race != "All":

        filtered = filtered[

            filtered["race"] == selected_race

        ]

    st.metric(

        "Characters Found",

        len(filtered)

    )

    display_table(

        filtered,

        [

            "name",
            "race",
            "aliases",
            "description",
            "sources"

        ]

    )

    st.divider()

    st.subheader("Character Details")

    if not filtered.empty:

        character_ids = filtered["id"].tolist()

        selected_id = st.selectbox(

            "Select a character",

            character_ids,

            format_func=get_entity_name

        )

        entity = graph.nodes[selected_id]

        st.header(
            entity.get("name", selected_id)
        )

        st.write(

            "**Race:**",

            format_values(
                entity.get("race"),
                "Unknown"
            )

        )

        st.write(

            "**Aliases:**",

            format_values(
                entity.get("aliases", []),
                "None registered"
            )

        )

        st.write(

            "**Description:**",

            format_values(
                entity.get("description"),
                "No description available"
            )

        )

        st.write(

            "**Literary Sources:**",

            format_values(
                entity.get("sources", [])
            )

        )

        st.subheader("Character Relationships")

        display_entity_relationships(
            selected_id
        )

    else:

        st.info(
            "No characters match your search."
        )


# ======================================================
# PAGE 4 - LOCATIONS EXPLORER
# ======================================================

elif page == "Locations Explorer":

    st.title("Locations Explorer")

    st.write(

        "Explore the geographical entities represented "
        "in the literary knowledge graph."

    )

    search = st.text_input(

        "Search location by name",

        placeholder="Example: Lothlórien or Rivendell"

    )

    col1, col2 = st.columns(2)

    location_types = sorted(

        locations["location_type"]

        .dropna()

        .unique()

        .tolist()

    )

    regions = sorted(

        locations["region"]

        .dropna()

        .unique()

        .tolist()

    )

    with col1:

        selected_type = st.selectbox(

            "Filter by location type",

            ["All"] + location_types

        )

    with col2:

        selected_region = st.selectbox(

            "Filter by region",

            ["All"] + regions

        )

    filtered = search_entities(
        locations,
        search
    )

    if selected_type != "All":

        filtered = filtered[

            filtered["location_type"]
            == selected_type

        ]

    if selected_region != "All":

        filtered = filtered[

            filtered["region"]
            == selected_region

        ]

    st.metric(

        "Locations Found",

        len(filtered)

    )

    display_table(

        filtered,

        [

            "name",
            "location_type",
            "region",
            "description",
            "sources"

        ]

    )

    st.divider()

    st.subheader("Location Details")

    if not filtered.empty:

        location_ids = filtered["id"].tolist()

        selected_id = st.selectbox(

            "Select a location",

            location_ids,

            format_func=get_entity_name

        )

        entity = graph.nodes[selected_id]

        st.header(
            entity.get("name", selected_id)
        )

        st.write(

            "**Location Type:**",

            format_values(
                entity.get("location_type"),
                "Unknown"
            )

        )

        st.write(

            "**Region:**",

            format_values(
                entity.get("region"),
                "Unknown"
            )

        )

        st.write(

            "**Description:**",

            format_values(
                entity.get("description"),
                "No description available"
            )

        )

        st.write(

            "**Literary Sources:**",

            format_values(
                entity.get("sources", [])
            )

        )

        st.subheader("Location Relationships")

        display_entity_relationships(
            selected_id
        )

    else:

        st.info(
            "No locations match your search."
        )


# ======================================================
# PAGE 5 - LITERARY SOURCES
# ======================================================

elif page == "Literary Sources":

    st.title("Literary Sources and Evidence")

    st.write(

        "Explore the bibliographic references and "
        "verification status of graph relationships."

    )

    st.metric(

        "Literary Sources",

        len(sources)

    )

    st.subheader("Bibliographic References")

    display_table(

        sources,

        sources.columns.tolist()

    )

    st.divider()

    st.subheader("Literary Verification Status")

    verification_distribution = (

        relationships["verification_status"]

        .map(format_status)

        .value_counts()

        .rename_axis("Status")

        .reset_index(name="Count")

    )

    st.dataframe(

        verification_distribution,

        hide_index=True,

        width="stretch"

    )

    total_relationships = len(relationships)

    verified_count = int(

        relationships["verification_status"]

        .isin(["verified", "literary_verified"])

        .sum()

    )

    other_count = (

        total_relationships

        - pending_count

        - verified_count

    )

    verified_percentage = (

        verified_count / total_relationships * 100

        if total_relationships > 0

        else 0

    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(

        "Total Relationships",

        total_relationships

    )

    col2.metric(

        "Pending Literary Review",

        pending_count

    )

    col3.metric(

        "Literary Verified",

        verified_count

    )

    col4.metric(

        "Other Statuses",

        other_count

    )

    st.progress(

        verified_percentage / 100,

        text=(
            f"Literary Verification Progress: "
            f"{verified_percentage:.1f}%"
        )

    )

    st.divider()

    st.subheader("Relationship Evidence Explorer")

    evidence = relationships.copy()

    evidence["source_name"] = evidence["source"].map(

        get_entity_name

    )

    evidence["target_name"] = evidence["target"].map(

        get_entity_name

    )

    relationship_types = sorted(

        evidence["relationship_type"]

        .dropna()

        .unique()

        .tolist()

    )

    selected_type = st.selectbox(

        "Filter by relationship type",

        ["All"] + relationship_types

    )

    source_ids = sorted({

        source_id

        for reference_list in evidence["sources"]

        if isinstance(reference_list, list)

        for source_id in reference_list

    })

    selected_source = st.selectbox(

        "Filter by literary source",

        ["All"] + source_ids

    )

    verification_options = sorted(

        evidence["verification_status"]

        .dropna()

        .unique()

        .tolist()

    )

    selected_verification = st.selectbox(

        "Filter by verification status",

        ["All"] + verification_options,

        format_func=lambda value: (

            "All"

            if value == "All"

            else format_status(value)

        )

    )

    if selected_type != "All":

        evidence = evidence[

            evidence["relationship_type"]
            == selected_type

        ]

    if selected_source != "All":

        evidence = evidence[

            evidence["sources"].map(

                lambda values: (

                    isinstance(values, list)

                    and selected_source in values

                )

            )

        ]

    if selected_verification != "All":

        evidence = evidence[

            evidence["verification_status"]
            == selected_verification

        ]

    st.metric(

        "Evidence Records",

        len(evidence)

    )

    display_table(

        evidence,

        [

            "id",
            "source_name",
            "relationship_type",
            "target_name",
            "sources",
            "chapter",
            "verification_status"

        ]

    )

    export_data = evidence.copy()

    export_data["sources"] = export_data["sources"].map(

        lambda value: format_values(
            value,
            empty_label=""
        )

    )

    st.download_button(

        label="Download Filtered Evidence CSV",

        data=export_data.to_csv(

            index=False

        ).encode("utf-8-sig"),

        file_name="literary_evidence.csv",

        mime="text/csv",

        disabled=evidence.empty

    )

    st.warning(

        "Structural validation does not constitute literary "
        "verification. Chapter references and semantic "
        "relationships require independent human review."

    )


# ======================================================
# FOOTER
# ======================================================

st.divider()

st.markdown(

    f"""
    <p class="project-footer">

    Middle-earth Knowledge Graph | {APP_VERSION}<br>

    Python · NetworkX · PyVis · Pandas · Streamlit<br>

    Educational and non-commercial fan-made project.<br>

    Inspired by the literary works of J. R. R. Tolkien.

    </p>
    """,

    unsafe_allow_html=True

)
