#!/usr/bin/env python3
import argparse
import json
from pathlib import Path
from typing import Any, Dict, List, Optional


TREE_PATH = Path("tree/reflection-tree.json")


def load_tree() -> Dict[str, Any]:
    with TREE_PATH.open(encoding="utf-8") as handle:
        return json.load(handle)


def index_nodes(tree: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
    return {node["id"]: node for node in tree["nodes"]}


def normalize_answer(answer: str) -> str:
    return answer.strip().upper()


def select_question_option(node: Dict[str, Any], answer: str) -> Dict[str, Any]:
    normalized = normalize_answer(answer)
    options = node.get("options", [])

    for option in options:
        if normalize_answer(option["key"]) == normalized:
            return option
        if normalize_answer(option["signal"]) == normalized:
            return option
        if normalize_answer(option["label"]) == normalized:
            return option

    valid = ", ".join(option["key"] for option in options)
    raise ValueError(f"Invalid answer '{answer}' for node {node['id']}. Valid keys: {valid}")


def parse_answers(raw_answers: Optional[str]) -> List[str]:
    if not raw_answers:
        return []
    parts = [part.strip() for part in raw_answers.split(",")]
    return [part for part in parts if part]


def run(tree: Dict[str, Any], answers: List[str]) -> None:
    nodes = index_nodes(tree)
    current_node_id = tree["startNodeId"]
    answer_index = 0
    last_signal = None
    path: List[str] = []

    print("=== Daily Reflection Tree Runner ===")
    print("Deterministic traversal. No LLM is used at runtime.")
    print()

    while current_node_id:
        node = nodes[current_node_id]
        path.append(current_node_id)
        node_type = node["type"]

        print(f"[{node['id']}] {node_type.upper()} — {node.get('title', '')}")
        if node.get("text"):
            print(node["text"])

        if node_type == "question":
            for option in node.get("options", []):
                print(f"  {option['key']}) {option['label']}")

            if answer_index >= len(answers):
                raw = input("Choose an option: ").strip()
            else:
                raw = answers[answer_index]
                answer_index += 1
                print(f"Chosen: {raw}")

            selected = select_question_option(node, raw)
            last_signal = selected["signal"]
            current_node_id = selected["next"]
            print(f"Signal: {last_signal}")
            print()
            continue

        if node_type == "decision":
            routes = node.get("routes", {})
            if last_signal in routes:
                route_signal = last_signal
            else:
                route_signal = next(iter(routes.keys()))
            current_node_id = routes[route_signal]
            print(f"Routed by signal: {route_signal}")
            print()
            continue

        current_node_id = node.get("next")
        print()

    print("=== End ===")
    print("Visited nodes:", " -> ".join(path))


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the Daily Reflection Tree deterministically.")
    parser.add_argument(
        "--answers",
        help="Comma-separated answers for question nodes, e.g. A,B,C,A,B,C,A,B",
        default="",
    )
    args = parser.parse_args()

    tree = load_tree()
    answers = parse_answers(args.answers)
    run(tree, answers)


if __name__ == "__main__":
    main()
