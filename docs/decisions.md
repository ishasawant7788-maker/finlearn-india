# Technical Decisions – FinLearn India

## 1. Programming Language: Python

**Decision:** Use Python.

**Why:** I am already learning Python, and it supports the calculations, content loading, data handling and testing required by FinLearn.

**Rejected:**  Java, because I currently know Python better, and the project's text processing, calculations, scripting and testing requirements fit Python well. Learning a new language would slow development within the six-week timeline.

**Trade-off:** Python is not the best choice for every type of large-scale application, but it is sufficient for this educational project.

## 2. Application Framework: Streamlit

**Decision:** Use Streamlit for the user interface.

**Why:** It allows me to build an interactive educational application using Python without initially learning a separate frontend framework.

**Rejected:** Flask or Django, because they offer more control over the UI and backend architecture but require more setup and frontend work than I need for this version.

**Trade-off:** Streamlit reruns the script after interactions and offers less control over the interface. I will keep application logic inside `core/` so it remains independent of the UI.

## 3. Database: SQLite

**Decision:** Use SQLite for learner progress.

**Why:** Per-concept progress and review scheduling need queries such as which concepts are due for review and which concepts a learner has struggled with. SQL makes this easier to manage.

**Rejected:** JSON files (filtering and updating would require custom logic) and PostgreSQL (a separate server is unnecessary for a local-first v1).

**Trade-off:** A hosted demo may lose its local database on restart. I will keep storage behind a `ProgressRepository` so it can be replaced later.

**Revisit if:** The application introduces real multi-user accounts.

## 4. Lesson Format: Markdown with YAML Front Matter

**Decision:** Store lesson explanations in Markdown with YAML metadata.

**Why:** Lessons contain mostly written explanations, examples and references. Markdown keeps this content readable and separate from Python code.

**Rejected:** Writing all lessons directly inside Python files, because that would mix educational content with application logic.

**Trade-off:** The application needs a content loader to read and validate lesson files.

## 5. Structured Facts: YAML

**Decision:** Store structured product and financial facts in separate YAML files.

**Why:** Structured data is easier to validate and update independently of lesson explanations.

**Rejected:** Hardcoding facts in lessons or Python files, because the same fact could then be duplicated in multiple places.

**Trade-off:** YAML files need consistent formatting and validation.

## 6. Volatile Financial Facts

**Decision:** Keep changing financial facts in a central data file with `as_of`, `source_url` and `verify_by` fields. Lessons will use placeholders instead of hardcoded changing values.

**Why:** Interest rates, limits and tax rules can change. Centralising them makes reviews and updates easier.

**Rejected:** Repeating changing figures throughout lesson text, because outdated information could remain unnoticed.

**Trade-off:** Facts must be checked and updated regularly.

## 7. Concept Structure and IDs

**Decision:** Give every lesson and concept a stable, unique ID. Concepts can have prerequisite relationships.

**Why:** Stable IDs allow quizzes, progress tracking and spaced review to refer to the same concepts consistently. Prerequisites help organise a meaningful learning sequence.

**Rejected:** Using lesson titles as identifiers, because titles may change.

**Trade-off:** Prerequisites form a graph, so I will validate the relationships and detect cycles.

## 8. Local-First Application

**Decision:** Keep v1 local-first, without user accounts.

**Why:** The first version is being developed and tested as a solo project. Accounts and authentication would add complexity without helping the core learning experience.

**Rejected:** Building login and multi-user functionality immediately.

**Trade-off:** Learner progress will be local to the application rather than synchronised across devices.

## 9. Testing: pytest

**Decision:** Use pytest.

**Why:** I need to verify financial calculations, content validation and progress-related logic independently of the Streamlit interface.

**Rejected:** prefer pytest since it has less boilerplate, plain assert, parametrised tests, which I'll use for calculators

**Trade-off:** Tests require additional development time, but reduce the risk of incorrect results.

## 10. Visualisations: Plotly

**Decision:** Use Plotly for interactive charts where needed.

**Why:** It can help users understand concepts such as compound growth and hypothetical investment growth visually.

**Rejected:** Using Plotly for every chart. I will use Streamlit's `st.line_chart` for simple charts and Plotly only when I need features such as hover details or scenario comparisons.

**Trade-off:** I will use charts only where they improve understanding, not just for decoration.

## 11. Version Control: Git and GitHub

**Decision:** Use Git for version control and GitHub for remote project storage.

**Why:** Git helps me track changes and return to earlier working versions. GitHub provides a public repository to document and demonstrate my work.

**Trade-off:** I need to commit changes regularly and write meaningful commit messages.

## 12. Tools Avoided Initially

- **Vector databases and RAG:** A few hundred curated educational content chunks do not justify a vector database in v1.
- **Local AI models:** Running models locally would be too demanding for my CPU and 6 GB RAM laptop.
- **Docker:** Docker Desktop uses a virtualisation environment that adds unnecessary resource overhead for this project.
## Note: Future AI Integration

An AI educational assistant is planned for Semester 4. It is deferred, not permanently rejected.

The separation of application logic into `core/`, along with stable concept IDs and source IDs, will help prepare the project for this future integration.

The AI assistant will support financial education, not personalised investment advice.