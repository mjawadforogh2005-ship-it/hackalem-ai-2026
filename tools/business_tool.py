def generate_report(topic: str, points: int = 3) -> str:
    """Generate a short business report outline for a topic."""
    lines = [f"Report on: {topic}", "-" * 30]
    for i in range(1, points + 1):
        lines.append(f"{i}. Key insight #{i} about {topic}")
    lines.append("-" * 30)
    lines.append("End of report.")
    return "\n".join(lines)