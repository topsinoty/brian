from brian.model.turn import Turn


def present(turn: Turn) -> str:
    if turn.finished:
        return turn.text

    return (
        f"Brian asks (conversation {turn.conversation}). "
        "Work it out yourself and reply with the answer tool, giving only the JSON object.\n\n"
        f"{turn.text}"
    )
