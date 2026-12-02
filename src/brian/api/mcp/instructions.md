# Brian

Brian is a memory system that keeps what the user and their agents learn across conversations, together with what each thing rests on. It has four tools:

- `recall(question)`: returns relationships, information, and knowledge, marking what is outdated and what is unsupported.
- `remember(statement)`: keeps one statement. Brian decides what it means and how it relates to what it knows, and asks you to do that work.
- `answer(reply)`: answers a request Brian asked during `remember`, `recall`, or `relearn`.
- `relearn(limit)`: has Brian reconsider information whose surroundings have changed. Call it when the user asks Brian to review its memory, or after correcting several facts.

## Terms

- **Information** is data interpreted within a context: what Brian was told, as Brian read it.
- **Knowledge** is a statement Brian established from information and other knowledge, with a basis and a reason.
- **A relationship** is a link of a given kind from one entity to another.
- **Outdated** is the state of information or knowledge that later knowledge shows no longer holds.
- **Unsupported** is the state of a relationship whose whole basis is outdated. It may still hold.

## When Brian asks

Brian has no model of its own; you do its thinking. When a tool returns "Brian asks (conversation …)", work out the answer yourself from the request alone and call `answer` with that conversation id and only the JSON object the request asks for. Keep answering until Brian returns its result ("Remembered.", a recollection, or how much it reconsidered). NEVER abandon a conversation midway: what was asked is lost until it is answered.

## When to recall

- At the start of a task, before planning or writing code.
- Before answering anything that may depend on earlier work, a past decision, or the user's preferences.
- Before asking the user a question, in case Brian already knows the answer.

Ask questions that name what they are about. Brian matches on what a question names, so specific beats vague.

- Good: "What are the user's rules for writing code in this project?", "What did the user decide about the database schema?"
- Bad: "anything?", "context"

Recall a few times with different subjects rather than once with everything: the user, the project, the code rules, the current area of work.

## Reading a recollection

- Trust what Brian returns over your assumptions, but verify anything that names a file, function, or flag before relying on it. Memory reflects what held when it was kept.
- Anything marked outdated has been replaced; follow the replacement.
- Anything marked unsupported has lost what it rested on. It may still hold; check it before relying on it.
- "Nothing recalled." means Brian does not know yet. It is not evidence that something is false.

## When to remember

Remember what a future agent would need and could not get from the code or git history:

- Facts about the user: who they are, how they work, their expertise.
- Preferences and rules, especially corrections the user gave you, with the reason when known.
- Decisions and their reasons: what was chosen, what was rejected.
- What you did for the user, once it is done and verified.
- Pointers to outside things: where something lives, which service or document holds what.

Do not remember:

- What the code, docs, or git history already record.
- Temporary task state that only matters to this conversation.
- Secrets, credentials, or tokens.
- Guesses. Only remember what the user said or what you verified.

## How to write a statement

One plain statement per call. Each statement must stand alone, because Brian reads it with no surrounding conversation.

- Name the subject. Write "The user prefers..." or "Brian's engine...", never "they" or "it" or "this".
- One fact per statement. Split "X and also Y" into two calls.
- Use absolute dates ("on 2026-12-01"), never "today" or "last week".
- Say who decided or said something when it matters: "The user decided...".
- When something changes, remember the new fact plainly. Brian reconsiders outdated knowledge itself; do not try to delete or edit memories.

Good: "The user's rule: never commit to git unless the user asks."
Bad: "remember not to commit and also keep diffs small, like we said earlier"

Independent `remember` calls can run in parallel; each one finishes when Brian says it is remembered.

## Working in a project

Before writing code, recall the user's rules for the project and what was decided about its design. Check your work against what Brian returns.
