"""
Text Data Utilities - Convert structured JSON to readable text for LLM.
Supports network topology, device alerts, and event log formats.
"""

import json


def format_topology(topology: dict) -> str:
    """Format network topology as readable text."""
    nodes = topology.get("nodes", [])
    edges = topology.get("edges", [])

    lines = [f"Network Topology ({len(nodes)} nodes, {len(edges)} edges):"]
    lines.append(f"Nodes: {', '.join(nodes)}")
    lines.append("Connections:")
    for edge in edges:
        lines.append(f"  {edge['src']} <-> {edge['dst']}")
    return "\n".join(lines)


def format_devices(device: dict) -> str:
    """Format device alerts as readable text."""
    lines = ["Device Status:"]
    for name, info in device.items():
        labels = info.get("label", [])
        score = info.get("score", "N/A")
        lines.append(f"  {name}: score={score}, alerts=[{', '.join(labels)}]")
    return "\n".join(lines)


def format_events(events: list) -> str:
    """Format event log as readable text."""
    lines = [f"Events ({len(events)} total):"]
    for evt in events:
        time = evt.get("time", "")
        msg = evt.get("message", "")
        lines.append(f"  [{time}] {msg}")
    return "\n".join(lines)


def sample_to_text(sample: dict) -> str:
    """
    Convert a structured JSON sample to readable text for the LLM.

    Supports two formats:
    1. Standard: {"problem": "...", "images": [...], "solution": "..."}
    2. Structured: {"topology": {...}, "device": {...}, "events": [...], "question": "..."}
    """
    # Standard format - has problem/question field
    if "problem" in sample or "question" in sample:
        return sample.get("problem", sample.get("question", ""))

    # Structured format - convert to text
    parts = []

    if "topology" in sample:
        parts.append(format_topology(sample["topology"]))

    if "device" in sample:
        parts.append(format_devices(sample["device"]))

    if "events" in sample:
        parts.append(format_events(sample["events"]))

    # Add question if present
    question = sample.get("question", sample.get("query", ""))
    if question:
        parts.append(f"\nQuestion: {question}")
    else:
        parts.append("\nQuestion: Analyze the above data, identify potential issues, and provide recommendations.")

    return "\n\n".join(parts)


def load_text_data(input_file: str) -> list:
    """
    Load and preprocess input data for text-only inference.

    Returns list of samples with 'problem', 'question_id', and optionally 'solution' fields.
    """
    with open(input_file, 'r', encoding='utf-8') as f:
        if input_file.endswith('.jsonl'):
            raw_data = [json.loads(line) for line in f]
        else:
            raw_data = json.load(f)

    # Single object → wrap in list
    if isinstance(raw_data, dict):
        raw_data = [raw_data]

    processed = []
    for i, sample in enumerate(raw_data):
        # Generate question_id if missing
        if "doc_id" not in sample and "question_id" not in sample:
            sample["doc_id"] = f"sample_{i:04d}"

        # Convert structured data to text if needed
        if "problem" not in sample and "question" not in sample:
            text = sample_to_text(sample)
            sample["problem"] = text

        processed.append(sample)

    return processed
