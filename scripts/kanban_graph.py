#!/usr/bin/env python3
"""Add the agent kanban tickets and their relations to the graphify graph (ticket 017).

graphify already indexes each ticket as a Markdown document, but only as text.
This pass, run after `graphify update .`, gives every ticket node a readable
label (`016-2 Erreurs de domaine…`) and adds typed edges:

- `parent_of`: an epic to its sub-tickets (`016` → `016-2`), from the ids;
- `depends_on`: from the explicit dependency block in a ticket's body (EXTRACTED);
- `touches`: a ticket to the source files its conversation names in backticks.

Each ticket node also carries its `assignee` (Agent Kanban's native field) as
`kanban_assignee`.

It only rewrites what it added before (`_origin: kanban`), so it is idempotent.
`--check` validates dependencies (unknown ticket, cycle, invalid blocks) and `assignee` (must be
one of the `users` in `board.yaml`) without writing. It also rejects what hides a ticket
from the Agent Kanban board or blurs it in the graph: no frontmatter or no title, a
`lane` missing from the `lanes` of `board.yaml`, and two files with the same number. It also warns, without
failing, when two open tickets assigned to different agents name the same file.
Tickets are read, never written: lanes and conversations stay as they are.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TASKS = ROOT / ".agentkanban" / "tasks"
BOARD = ROOT / ".agentkanban" / "board.yaml"
GRAPH = ROOT / "graphify-out" / "graph.json"

ORIGIN = "kanban"
# Assignees that work in parallel; a person's tickets wait on them, not on code.
AGENTS = {"claude", "codex"}
TICKET_ID = re.compile(r"(?<![\d-])(\d{3}(?:-\d+)?)(?![\d])")
FILE_NAME = re.compile(r"^task_\d{8}_(\d{3}(?:-\d+)?)_")
CODE_SPAN = re.compile(r"`([^`\s]+\.[A-Za-z]{1,5})(?::\d+)?`")
DEPENDENCIES_BEGIN = "<!-- BEGIN KANBAN DEPENDENCIES -->"
DEPENDENCIES_END = "<!-- END KANBAN DEPENDENCIES -->"
DEPENDENCY_LINE = re.compile(
    r"Dépendances\s*:\s*(aucune|\d{3}(?:-\d+)?(?:\s*,\s*\d{3}(?:-\d+)?)*)"
)


def node_id(path: str) -> str:
    """graphify's id for a file: its path without extension, as snake case."""
    return re.sub(r"[^a-z0-9]+", "_", str(Path(path).with_suffix("")).lower()).strip(
        "_"
    )


def unquoted_colons(text: str) -> list[str]:
    """Frontmatter keys whose plain value holds `: `, which is invalid YAML.

    Agent Kanban drops a ticket whose frontmatter does not parse: it vanishes
    from the board without any message.
    """
    if not text.startswith("---\n"):
        return []
    head = text[4 : text.find("\n---", 4)]
    keys = []
    for line in head.splitlines():
        key, sep, value = line.partition(": ")
        value = value.strip()
        if sep and not line.startswith(" ") and value[:1] not in "\"'[{|>":
            if ": " in value or value.endswith(":"):
                keys.append(key)
    return keys


def frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        return {}
    head = text[4 : text.find("\n---", 4)]
    fields = {}
    for line in head.splitlines():
        key, sep, value = line.partition(":")
        if sep and not line.startswith(" "):
            fields[key.strip()] = value.strip().strip('"')
    return fields


def ticket_list(value: str) -> list[str]:
    return TICKET_ID.findall(value)


def body_dependencies(text: str) -> tuple[list[str], list[str]]:
    """Read only the canonical block, never historical conversation or examples."""
    body = text.split("\n---", 1)[1] if text.startswith("---\n") else text
    if DEPENDENCIES_BEGIN not in body and DEPENDENCIES_END not in body:
        return [], []
    if body.count(DEPENDENCIES_BEGIN) != 1 or body.count(DEPENDENCIES_END) != 1:
        return [], ["invalid or repeated dependencies block"]
    start = body.index(DEPENDENCIES_BEGIN) + len(DEPENDENCIES_BEGIN)
    end = body.index(DEPENDENCIES_END)
    line = DEPENDENCY_LINE.fullmatch(body[start:end].strip()) if end >= start else None
    if line is None:
        return [], [
            "invalid dependencies block; use Dépendances : 015, 016-2 or aucune"
        ]
    return sorted(set(ticket_list(line.group(1)))), []


def read_tickets() -> dict[str, dict]:
    tickets: dict[str, dict] = {}
    for path in sorted(TASKS.glob("task_*.md")):
        match = FILE_NAME.match(path.name)
        if not match:
            continue
        text = path.read_text(encoding="utf-8")
        fields = frontmatter(text)
        previous = tickets.get(match.group(1))
        if previous is not None:
            # A second file with the same number would silently replace the
            # first in the graph; keep the first and report both.
            previous.setdefault("board_errors", []).append(
                f"number also used by {path.relative_to(ROOT).as_posix()}"
            )
            continue
        board_errors = []
        if not fields:
            board_errors.append("no frontmatter, Agent Kanban hides the ticket")
        elif not fields.get("title"):
            board_errors.append("no title, Agent Kanban hides the ticket")
        dependencies, dependency_errors = body_dependencies(text)
        if "dependsOn" in fields:
            dependency_errors.append(
                "move dependsOn from frontmatter into the body block"
            )
        tickets[match.group(1)] = {
            "path": path.relative_to(ROOT).as_posix(),
            "title": fields.get("title", path.stem),
            "lane": fields.get("lane", ""),
            "depends_on": dependencies,
            "dependency_errors": dependency_errors,
            "assignee": fields.get("assignee", ""),
            "unquoted": unquoted_colons(text),
            "board_errors": board_errors,
            "body": text,
        }
    return tickets


def board_users(path: Path = BOARD) -> list[str]:
    """The `users` list of board.yaml, block (`- a`) or flow (`[a, b]`) style."""
    return board_list("users", path)


def board_lanes(path: Path = BOARD) -> list[str]:
    """The `lanes` of board.yaml; a ticket in any other lane is not shown."""
    return board_list("lanes", path)


def board_list(name: str, path: Path = BOARD) -> list[str]:
    """A top-level list of board.yaml, block (`- a`) or flow (`[a, b]`) style."""
    if not path.exists():
        return []
    lines = path.read_text(encoding="utf-8").splitlines()
    for i, line in enumerate(lines):
        if not line.startswith(f"{name}:"):
            continue
        inline = line.partition(":")[2].strip()
        if inline:
            return [
                u.strip().strip("'\"")
                for u in inline.strip("[]").split(",")
                if u.strip()
            ]
        users = []
        for item in lines[i + 1 :]:
            if not item.lstrip().startswith("- "):
                break
            users.append(item.lstrip()[2:].strip().strip("'\""))
        return users
    return []


def problems(
    tickets: dict[str, dict],
    users: list[str] | None = None,
    lanes: list[str] | None = None,
) -> list[str]:
    users = board_users() if users is None else users
    lanes = board_lanes() if lanes is None else lanes
    errors = [
        f"{key}: dependency names unknown ticket {dep}"
        for key, ticket in tickets.items()
        for dep in ticket["depends_on"]
        if dep not in tickets
    ]
    errors += [
        f"{key}: {error}"
        for key, ticket in tickets.items()
        for error in ticket.get("dependency_errors", [])
    ]
    errors += [
        f"{key}: quote the {field} value, its `: ` is invalid YAML"
        for key, ticket in tickets.items()
        for field in ticket.get("unquoted", [])
    ]
    errors += [
        f"{key}: assignee {ticket['assignee']} is not in board.yaml users"
        for key, ticket in tickets.items()
        if ticket.get("assignee") and ticket["assignee"] not in users
    ]
    errors += [
        f"{key}: {error}"
        for key, ticket in tickets.items()
        for error in ticket.get("board_errors", [])
    ]
    errors += [
        f"{key}: lane {ticket['lane']} is not in board.yaml lanes, "
        "Agent Kanban hides the ticket"
        for key, ticket in tickets.items()
        if lanes and ticket.get("lane") and ticket["lane"] not in lanes
    ]
    state: dict[str, str] = {}

    def visit(key: str, trail: list[str]) -> None:
        if state.get(key) == "done":
            return
        if state.get(key) == "open":
            cycle = trail[trail.index(key) :] + [key]
            errors.append("dependency cycle: " + " → ".join(cycle))
            return
        state[key] = "open"
        for dep in tickets[key]["depends_on"]:
            if dep in tickets:
                visit(dep, trail + [key])
        state[key] = "done"

    for key in tickets:
        visit(key, [])
    return errors


def mentioned_paths(body: str) -> set[str]:
    """Code paths a ticket names in backticks.

    Bare file names are too ambiguous, and Markdown files are mostly read as
    references (the guide, a decision record), not edited by the ticket.
    """
    return {
        m.lstrip("./")
        for m in CODE_SPAN.findall(body)
        if "/" in m and not m.endswith(".md")
    }


def same_file(a: str, b: str) -> bool:
    return a == b or a.endswith("/" + b) or b.endswith("/" + a)


def overlaps(tickets: dict[str, dict]) -> list[str]:
    """Files named by open tickets of two different agents."""
    open_work = sorted(
        (key, t["assignee"], mentioned_paths(t["body"]))
        for key, t in tickets.items()
        if t.get("assignee") in AGENTS and t["lane"] != "done"
    )
    warnings = []
    for i, (key, who, paths) in enumerate(open_work):
        for other, other_who, other_paths in open_work[i + 1 :]:
            if who == other_who:
                continue
            shared = sorted(
                {a for a in paths if any(same_file(a, b) for b in other_paths)}
            )
            if shared:
                warnings.append(
                    f"{key} ({who}) and {other} ({other_who}) both name "
                    + ", ".join(shared)
                )
    return warnings


def file_nodes(graph: dict) -> dict[str, str]:
    """Source path → id of the node that stands for the whole file."""
    ids = {n["id"] for n in graph["nodes"]}
    files = {}
    for n in graph["nodes"]:
        source = n.get("source_file")
        if source and node_id(source) in ids:
            files[source] = node_id(source)
    return files


def resolve(mention: str, files: dict[str, str]) -> str | None:
    """A path as a ticket writes it (often relative to backend/) → a file node."""
    mention = mention.lstrip("./")
    if mention in files:
        return files[mention]
    matches = {i for p, i in files.items() if p.endswith("/" + mention)}
    return matches.pop() if len(matches) == 1 else None


def edge(source: str, target: str, relation: str, confidence: str, origin: str):
    return {
        "source": source,
        "target": target,
        "relation": relation,
        "_origin": ORIGIN,
        "confidence": confidence,
        "confidence_score": 1.0 if confidence == "EXTRACTED" else 0.7,
        "source_file": origin,
        "weight": 1.0,
    }


def enrich(graph: dict, tickets: dict[str, dict]):
    graph["nodes"] = [n for n in graph["nodes"] if n.get("_origin") != ORIGIN]
    graph["links"] = [e for e in graph["links"] if e.get("_origin") != ORIGIN]
    nodes = {n["id"]: n for n in graph["nodes"]}
    files = file_nodes(graph)

    ids = {}
    for key, ticket in tickets.items():
        ids[key] = node_id(ticket["path"])
        node = nodes.get(ids[key])
        if node is None:
            node = {"id": ids[key], "file_type": "document", "_origin": ORIGIN}
            node["source_file"] = ticket["path"]
            graph["nodes"].append(node)
        node["label"] = f"{key} {ticket['title']}"
        node["norm_label"] = node["label"].lower()
        node["kanban_lane"] = ticket["lane"]
        if ticket.get("assignee"):
            node["kanban_assignee"] = ticket["assignee"]
        else:
            node.pop("kanban_assignee", None)

    links = []
    for key, ticket in tickets.items():
        parent = key.rsplit("-", 1)[0]
        if parent != key and parent in tickets:
            links.append(
                edge(ids[parent], ids[key], "parent_of", "EXTRACTED", ticket["path"])
            )
        declared = set(ticket["depends_on"]) & tickets.keys()
        for dep in sorted(declared):
            links.append(
                edge(ids[key], ids[dep], "depends_on", "EXTRACTED", ticket["path"])
            )
        touched = {resolve(m, files) for m in CODE_SPAN.findall(ticket["body"])}
        for target in sorted(t for t in touched if t):
            links.append(edge(ids[key], target, "touches", "INFERRED", ticket["path"]))
    graph["links"].extend(links)
    return links


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--graph", type=Path, default=GRAPH)
    parser.add_argument("--check", action="store_true", help="validate only")
    args = parser.parse_args()

    tickets = read_tickets()
    errors = problems(tickets)
    for error in errors:
        print(error, file=sys.stderr)
    for warning in overlaps(tickets):
        print("warning: " + warning, file=sys.stderr)
    if args.check or errors:
        return 1 if errors else 0

    graph = json.loads(args.graph.read_text(encoding="utf-8"))
    links = enrich(graph, tickets)
    args.graph.write_text(
        json.dumps(graph, ensure_ascii=False, separators=(",", ":")), encoding="utf-8"
    )
    counts: dict[str, int] = {}
    for link in links:
        counts[link["relation"]] = counts.get(link["relation"], 0) + 1
    print(
        f"{len(tickets)} tickets: " + ", ".join(f"{n} {r}" for r, n in counts.items())
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
