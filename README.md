# Middle-earth Knowledge Graph

### V1.0 — Graph-Based Literary Knowledge Exploration

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/Python-3.13-blue)
![Tests](https://img.shields.io/badge/tests-32%20passed-brightgreen)
![Literary Review](https://img.shields.io/badge/literary%20review-pending-yellow)

## Project Overview

Middle-earth Knowledge Graph is an independent, non-commercial educational project inspired by J.R.R. Tolkien's *The Hobbit* and *The Lord of the Rings*. It explores graph theory, knowledge representation, data engineering and interactive visualization through manually curated literary entities and relationships.

## V1.0 Metrics

| Metric | Result |
|---|---:|
| Characters | 50 |
| Locations | 25 |
| Nodes | 75 |
| Edges | 183 |
| Relationship types | 24 |
| Literary sources | 4 |
| Weakly connected components | 1 |
| Isolated nodes | 0 |
| Graph density | 0.0330 |
| Structural validation errors | 0 |
| Automated tests | 32/32 passed |

## Architecture

```mermaid
flowchart TD
    A[Literary sources] --> B[Manual data curation]
    B --> C[JSON datasets]
    C --> D[Data loader and validation]
    D --> E[NetworkX MultiDiGraph]
    E --> F[Graph statistics]
    E --> G[PyVis visualization]
    E --> H[JSON export]
    F --> I[Streamlit application]
    G --> I
    G --> J[HTML export]
    K[Pytest] --> D
    K --> E
    K --> G
```

## Data Model

The directed multigraph supports multiple relationships between the same entities. Character and location nodes have unique identifiers, names, entity types, descriptions, aliases and source references. Character nodes include race; location nodes include location type and region.

Edges have unique identifiers, source and target entities, relationship types, literary sources, chapter references and verification status. Examples include ALLY_OF, FRIEND_OF, VISITED, RULES, LOCATED_IN and TRAVELLED_WITH.

## Application Features

- **Overview Dashboard:** graph metrics, relationship distribution and most connected entities.
- **Interactive Knowledge Graph:** color-coded nodes, directed edges, zoom, navigation, draggable nodes, tooltips and HTML export.
- **Characters Explorer:** search by name or alias, inspect attributes and relationships.
- **Locations Explorer:** browse locations and incoming/outgoing relationships.
- **Literary Sources Explorer:** source references, chapter references, verification status, filters and CSV export.

## Technology Stack

Python 3.13, NetworkX, PyVis, Streamlit, Pandas, JSON, HTML, CSS, Pytest, Git and GitHub.

## Project Structure

```text
middle-earth-knowledge-graph/
├── assets/
├── data/
│   ├── characters.json
│   ├── locations.json
│   ├── relationships.json
│   └── sources.json
├── docs/
│   └── VALIDATION_REPORT_V1.md
├── outputs/
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── graph_builder.py
│   ├── graph_visualizer.py
│   └── theme.py
├── tests/
│   ├── test_data.py
│   ├── test_graph.py
│   └── test_integration.py
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Use Python 3.13. From the project root, create and activate a virtual environment (Windows PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Running the Application

```powershell
python -m src.data_loader
python -m src.graph_builder
python -m src.graph_visualizer
python -m streamlit run app.py
```

Open http://localhost:8501 in your browser.

## Generated Outputs

- `outputs/middle_earth_graph.json`: structured graph data.
- `outputs/graph_statistics.json`: graph metrics.
- `outputs/middle_earth_graph.html`: interactive browser visualization.

## Automated Testing

```powershell
python -m pytest -v
```

| Category | Passed | Failed |
|---|---:|---:|
| Data validation | 12 | 0 |
| Graph validation | 14 | 0 |
| Integration testing | 6 | 0 |
| Total | 32 | 0 |

Validation date: November 28, 2026. Environment: Windows, Python 3.13.14, Pytest 9.2.0.

```text
32 passed in 1.11s
```

Tests cover dataset availability, unique identifiers, referential integrity, graph topology, attribute preservation, tooltip generation, HTML export, Unicode labels and exported node/edge identifiers and endpoints.

See the [Technical Validation Report](docs/VALIDATION_REPORT_V1.md).

## Literary Sources

| ID | Publication | Original publication year |
|---|---|---:|
| TH | The Hobbit | 1937 |
| LOTR_FOTR | The Fellowship of the Ring | 1954 |
| LOTR_TTT | The Two Towers | 1954 |
| LOTR_ROTK | The Return of the King | 1955 |

Author: J.R.R. Tolkien.

## Data Governance and Limitations

All 183 relationships are marked `pending_literary_review`. Technical validation establishes structural consistency, not literary accuracy. The dataset is manually curated and represents only a subset of Middle-earth. Full browser automation, complete code coverage measurement and large-scale performance benchmarking are outside V1.0. The complete interface regression following the theme update has not been independently documented.

## Potential Future Development

Expanded entity categories, geospatial representation, narrative timelines, centrality analysis, community detection, Neo4j/Cypher, semantic search and GraphRAG with human verification. These are possible extensions, not implemented V1.0 features.

## Author

**Raquel Cruz** — Systems Analysis and Development.

[GitHub profile](https://github.com/raquelquiterio2014-byte)

## Intellectual Property and Disclaimer

This is an independent, non-commercial educational fan project, not affiliated with or endorsed by the Tolkien Estate or other rights holders. Rights in Tolkien's literary universe remain with their respective owners. Third-party images and visual assets may be distributed only with appropriate permissions or licenses.

## Version Status

**V1.0 — Automated technical validation PASSED; literary verification PENDING.**

---

**75 Nodes | 183 Edges | 24 Relationship Types | 32 Tests Passed**
