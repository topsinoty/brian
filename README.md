# Brian

Brian is a memory system that keeps what its user and their agents learn, together with what each thing rests on. It has no model of its own: the client connected to it does its thinking. See [docs/FOUNDATION.md](docs/FOUNDATION.md) and [docs/CORE.md](docs/CORE.md).

## Requirements

- Python 3.12 or later
- [uv](https://docs.astral.sh/uv/)

## Install

```sh
git clone <this repository> brian
cd brian
uv tool install --editable .
```

This installs `brian_mcp` (the MCP server) and `console_api` (the console) into `~/.local/bin`.

## MCP server

The MCP server lets any MCP client (Claude, ChatGPT, Codex, Claude Code) use Brian over HTTP. The owner signs in with GitHub.

1. Create a GitHub OAuth app at <https://github.com/settings/developers>:
   - Homepage URL: the public address of the server, for example `https://brian.example.com`.
   - Authorization callback URL: that address followed by `/callback`.
2. Copy the example settings and fill in the required values:

   ```sh
   mkdir -p ~/.brian
   cp src/brian/api/mcp/.env.example ~/.brian/environment
   ```

   | Setting | Meaning |
   | --- | --- |
   | `BRIAN_URL` | The public address of the server. |
   | `BRIAN_GITHUB_CLIENT_ID`, `BRIAN_GITHUB_CLIENT_SECRET` | The GitHub OAuth app. |
   | `BRIAN_OWNER` | The GitHub login allowed to sign in. |

3. Run it as a systemd user service:

   ```sh
   cp brian.service ~/.config/systemd/user/
   systemctl --user daemon-reload
   systemctl --user enable --now brian
   ```

   It listens on `127.0.0.1:7337`. Put a reverse proxy or tunnel in front of it so that `BRIAN_URL` reaches that port.
4. Add `BRIAN_URL/mcp` as a connector in your MCP client, for example:

   ```sh
   claude mcp add --transport http brian https://brian.example.com/mcp
   ```

   The client opens GitHub to sign in.

### Sleep

While asleep, Brian relearns in the background with a local model. Set `BRIAN_SLEEP_COMMAND` to a command that reads a request on standard input and prints the answer, for example `ollama run qwen3:1.7b`. Leave it empty to keep Brian awake.

## Console

The console talks to Brian in a terminal, with a model command doing Brian's thinking. By default it uses [pi](https://github.com/badlogic/pi-mono).

```sh
console_api
```

Settings are in `src/brian/api/console/.env.example`; export them in your shell to change them.

## Development

```sh
uv sync
uvx mypy --python-executable .venv/bin/python src
uvx pyright --pythonpath .venv/bin/python src
```
