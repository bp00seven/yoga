"""Format structured sutra explanations."""
def fmt(literal, deeper, practical, insight=None):
    parts = [
        f"**Literal Meaning:** {literal}",
        f"**Deeper Intent:** {deeper}",
        f"**Practical Application:** {practical}",
    ]
    if insight:
        parts.append(f"**Contemplative Insight:** {insight}")
    return "\n\n".join(parts)
