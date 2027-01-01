# Equipment Desk: Unit 4 Example

An assistant that looks up and reserves equipment by calling tools, first as Python functions and then through MCP servers. See [REQUIREMENTS.md](REQUIREMENTS.md) for what it does and how it compares with Lab 4.

## Run It

1. Start LM Studio's server with a model that is good at tool use, and put the model's name in `settings.toml`.
2. Chat, with the tools in the same program:

   ```
   uv sync
   uv run app.py chat
   ```

   Try *Is there a camera I can borrow on February 3 and 4, 2027?*

3. Chat, with the tools from the MCP servers. Start the equipment desk's server in one terminal:

   ```
   uv run desk_server.py
   ```

   Then run the app in another one. It starts the calendar server by itself.

   ```
   uv run app.py chat --mcp
   ```

4. Measure how well a model uses the tools, with the prompts in `tool_cases.json`:

   ```
   uv run app.py measure
   uv run app.py measure --model another-model-name
   ```

To use the server in LM Studio, start `desk_server.py` and copy the entry in `mcp.json` into LM Studio's own `mcp.json`. LM Studio has its own setting for approving tool calls. This app's approval step doesn't apply there.

## Run the Tests and the Linter

```
uv run pytest
uv run ruff check .
```

## Layout

| File | What it does |
| --- | --- |
| `desk.py` | The tools: ordinary Python functions |
| `toolbox.py` | Makes tool definitions, and runs tools, from functions or from MCP servers |
| `agent.py` | The tool-calling loop |
| `desk_server.py` | The MCP server for the equipment desk |
| `calendar_server.py` | A second, small MCP server |
| `app.py` | The chat, and the measurement |

## Things to Notice

- `agent.py` doesn't know where the tools come from. It works the same way with functions and with MCP.
- The approval is in the program, not in the prompt. A model can ignore a prompt, but it can't skip the `if` statement.
- `check_availability` doesn't return the name of the person who has the item. If a tool never returns something private, the model can't repeat it.

---

Example for CS 213, by Brian Bird, 2026. Parts were drafted using Claude. Licensed under the Creative Commons Attribution-ShareAlike 4.0 International License.
