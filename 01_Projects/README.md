# Projects — naming & layout standard

Folder name: `<Topic>-<Type>`
- **Topic**: short English name, hyphen-separated, letters/digits only (e.g. `NR-Sidelink-Mode2`)
- **Type**: `Thesis` | `Paper` | `Proposal` | `Report` | `Course` | `Study`

Each project contains: `Papers/`, `00_Management/`, `01_Literature-Review/`, `02_Research-Design/`,
`03_Experiments/`, `04_Writing/`, `05_Presentations/`, `06_Deliverables/` and a home note `<Folder>.md`.

Shared knowledge (paper notes, concepts, claims) lives in `02_Knowledge-Base/` and is linked to a
project with the property `project: ["[[<Folder>]]"]`.

Create a project:  `python3 Research/_scripts/new_project.py <Topic> --type <Type> --title-en "..." --push`
Commit messages: English, imperative mood (e.g. "Add project X", "Update literature matrix").
