from brian.model.recollection import Recollection


def describe(recollection: Recollection) -> tuple[str, ...]:
    if not recollection.entities:
        return ("Nothing recalled.",)

    names = {entity.id: entity.name for entity in recollection.entities}
    lines: list[str] = []

    for relationship in recollection.relationships:
        subject = names[relationship.subject]
        target = names[relationship.target]
        line = f"relationship: {subject} {relationship.kind} {target} (holds: {relationship.holds})"
        lines.append(mark(line, relationship.id, recollection))

    for information in recollection.information:
        line = f"information: {information.interpretation.statement}"
        lines.append(mark(line, information.id, recollection))

    for knowledge in recollection.knowledge:
        line = f"knowledge: {knowledge.statement} (because: {knowledge.reasoning})"
        lines.append(mark(line, knowledge.id, recollection))

    return tuple(lines)


def mark(line: str, record_id: str, recollection: Recollection) -> str:
    if record_id in recollection.unsupported:
        return f"{line} [unsupported: what it rests on no longer holds; it may still hold]"

    if record_id not in recollection.outdated:
        return line

    replacements = [each.statement for each in recollection.knowledge if record_id in each.supersedes]

    if not replacements:
        return f"{line} [outdated]"

    return f"{line} [outdated, replaced by: {'; '.join(replacements)}]"
