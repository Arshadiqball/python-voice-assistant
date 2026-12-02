"""Route a final voice caption to an intent."""
from __future__ import annotations

def route(caption: str) -> dict:
    text = " ".join(caption.lower().split())
    if not text:
        raise ValueError("caption required")
    if text.startswith("what time") or text.startswith("tell me the time"):
        return {"intent": "time", "slot": ""}
    if text.startswith("remember "):
        note = caption.strip()[9:].strip()
        if not note:
            raise ValueError("note required")
        return {"intent": "remember", "slot": note}
    return {"intent": "unknown", "slot": caption.strip()}

def main() -> None:
    print(route("remember buy milk"))

if __name__ == "__main__":
    main()
