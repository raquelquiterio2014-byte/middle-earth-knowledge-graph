# Middle-earth Knowledge Graph
## V1.0 — Technical Validation Report

**Validation date:** November 28, 2026  
**Version:** 1.0.0  
**Project type:** Educational Knowledge Graph  
**Automated validation status:** PASSED

---

## 1. Executive Summary

Middle-earth Knowledge Graph V1.0 is an educational software project designed to represent characters, locations, and relationships from J.R.R. Tolkien's literary universe through graph-based data modeling and interactive visualization.

The system successfully passed all 32 automated tests, covering data integrity, graph construction, structural consistency, integration, Unicode handling, and HTML visualization export.

## 2. Testing Environment

| Component | Specification |
|---|---|
| Operating System | Windows |
| Python | 3.13.14 |
| Pytest | 9.2.0 |
| NetworkX | 3.7 |
| PyVis | 0.3.2 |
| Streamlit | 1.67.0 |
| Graph architecture | Directed multigraph |

## 3. Dataset Metrics

| Metric | Result |
|---|---:|
| Characters | 50 |
| Locations | 25 |
| Total nodes | 75 |
| Total edges | 183 |
| Relationship types | 24 |
| Literary sources | 4 |
| Isolated nodes | 0 |
| Weakly connected components | 1 |
| Graph density | 0.0330 |
| Structural validation errors | 0 |

## 4. Automated Testing Results

| Test category | Total | Passed | Failed |
|---|---:|---:|---:|
| Data validation | 12 | 12 | 0 |
| Graph validation | 14 | 14 | 0 |
| Integration testing | 6 | 6 | 0 |
| Total | 32 | 32 | 0 |

**Success rate:** 100%

**Execution time:** 1.11 seconds

**Final Pytest output:** 32 passed in 1.11s

## 5. Data Validation

The automated data validation suite confirmed:

- Successful dataset loading.
- Required dataset availability.
- Expected entity and relationship counts.
- Unique entity identifiers.
- Unique relationship identifiers.
- Valid relationship endpoints.
- Valid literary source references.
- Expected relationship type count.
- Zero structural validation errors.

## 6. Graph Validation

The graph validation suite confirmed:

- Directed multigraph architecture.
- Correct node and edge counts.
- Absence of isolated nodes.
- Weak connectivity across the entire graph.
- Expected graph density.
- Correct entity classification.
- Selected entity relationship counts.
- Consistent graph statistics.

## 7. Integration Testing

Integration tests successfully verified:

- Dataset-to-graph processing.
- Preservation of node attributes.
- Preservation of relationship attributes.
- Node tooltip generation.
- Edge tooltip generation.
- HTML visualization generation.
- Unicode label preservation.
- Export of all 75 nodes and 183 edges.
- Preservation of exported identifiers.
- Valid exported edge endpoints.

## 8. Manual Functional Testing

Manual checks were performed on the following application modules:

- Overview Dashboard.
- Interactive Knowledge Graph.
- Characters Explorer.
- Locations Explorer.
- Literary Sources Explorer.

The updated visual theme and interactive node and edge tooltips were also manually checked.

## 9. Defect Resolution

During automated testing, the initial HTML validation test failed because it searched for an accented character directly in the raw HTML representation.

The test was improved to extract and decode the embedded JSON datasets before validating their contents.

The updated test also verifies exported node identifiers, edge identifiers, graph size, and relationship endpoints.

After this improvement, all 32 automated tests passed.

## 10. Limitations

Technical validation does not establish literary accuracy.

All 183 relationships remain classified as pending literary review.

The project uses manually curated literary data and does not claim to represent the complete Middle-earth universe.

The automated suite does not provide full browser automation or complete code coverage measurement.

The complete interface regression after the visual theme update has not been independently documented.

Third-party visual assets require appropriate usage permissions before public distribution.

## 11. Final Assessment

Middle-earth Knowledge Graph V1.0 successfully completed its automated technical validation suite.

The system demonstrated structural consistency, successful graph construction, preserved data attributes, and functional HTML export.

**Automated technical validation: PASSED**

**Literary validation: PENDING**

**Release status: Ready for final documentation and pre-release checks.**

---

*Independent educational project inspired by the literary works of J.R.R. Tolkien. Not affiliated with or endorsed by the Tolkien Estate or other rights holders.*