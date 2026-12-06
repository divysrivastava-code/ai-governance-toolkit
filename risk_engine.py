"""Transparent, illustrative AI risk scoring; not a compliance certification."""
def assess(likelihood: int, impact: int, effectiveness: int) -> dict:
    """Effectiveness is a user-estimated percentage, not verified evidence."""
    for name, value, low, high in (
        ("likelihood", likelihood, 1, 5), ("impact", impact, 1, 5),
        ("effectiveness", effectiveness, 0, 100),
    ):
        if type(value) is not int or not low <= value <= high:
            raise ValueError(f"{name} must be an integer between {low} and {high}")
    inherent = likelihood * impact
    residual = round(inherent * (1 - effectiveness / 100), 2)
    def band(score):
        return "Critical" if score >= 20 else "High" if score >= 12 else "Medium" if score >= 6 else "Low"
    return {"inherent": inherent, "residual": residual,
            "inherent_band": band(inherent), "residual_band": band(residual)}
