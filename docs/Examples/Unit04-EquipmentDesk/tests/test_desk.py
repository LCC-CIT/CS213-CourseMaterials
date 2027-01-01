import asyncio
from datetime import date
from types import SimpleNamespace as Obj

import pytest
from mcp import Client

import calendar_server
import desk
import desk_server
from agent import run_agent
from toolbox import FunctionToolbox, McpToolbox, ToolError

DAY = date(2027, 2, 8)


@pytest.fixture(autouse=True)
def fresh_reservations(monkeypatch):
    monkeypatch.setattr(desk, "reservations", {"CAM-1": [(DAY, DAY, "Ana")]})


class Reply:
    """One message from a pretend model: an answer, or a list of tool calls."""

    def __init__(self, content=None, calls=()):
        self.content = content
        self.tool_calls = [
            Obj(id=f"call-{n}", function=Obj(name=name, arguments=arguments))
            for n, (name, arguments) in enumerate(calls)
        ]

    def model_dump(self, **kwargs):
        return {"role": "assistant", "content": self.content}


def run(replies, approve=lambda *_: True, toolbox=None, **kwargs):
    """Run the agent with a pretend model. Returns the run and the messages."""
    replies = iter(replies)

    async def create(**_):
        return Obj(choices=[Obj(message=next(replies))])

    client = Obj(chat=Obj(completions=Obj(create=create)))
    messages = []
    toolbox = toolbox or FunctionToolbox(desk.TOOLS)
    result = asyncio.run(run_agent(client, "m", toolbox, messages, approve, **kwargs))
    return result, messages


RESERVE = (
    "reserve",
    '{"item_id": "TRI-1", "first_day": "2027-02-08", "last_day": "2027-02-08", "name": "Sam"}',
)


def test_definitions_come_from_type_hints_and_docstrings():
    tool = FunctionToolbox(desk.TOOLS).definitions[1]["function"]
    assert tool["name"] == "check_availability"
    assert tool["parameters"]["required"] == ["item_id", "first_day", "last_day"]
    assert tool["parameters"]["properties"]["first_day"]["format"] == "date"


def test_parallel_calls_each_get_a_result():
    calls = [("find_equipment", '{"word": "camera"}'), ("find_equipment", '{"word": "tripod"}')]
    result, messages = run([Reply(calls=calls), Reply("Here they are.")])
    results = [m for m in messages if m["role"] == "tool"]
    assert [m["tool_call_id"] for m in results] == ["call-0", "call-1"]
    assert result.answer == "Here they are."


@pytest.mark.parametrize(
    "call",
    [
        ("make_coffee", "{}"),  # a tool that doesn't exist
        ("find_equipment", "{oops"),  # not JSON
        ("check_availability", '{"item_id": "TRI-1", "first_day": "soon", "last_day": "later"}'),
        ("check_availability", RESERVE[1].replace("TRI-1", "TRI-9")),  # no such item
    ],
)
def test_errors_go_back_to_the_model(call):
    result, messages = run([Reply(calls=[call]), Reply("Sorry!")])
    assert messages[1]["content"].startswith("Error:")
    assert result.errors == 1 and result.finished


def test_the_loop_stops_at_the_step_limit():
    forever = (Reply(calls=[("find_equipment", '{"word": ""}')]) for _ in range(100))
    result, _ = run(forever, max_steps=3)
    assert len(result.calls) == 3 and not result.finished


def test_nothing_is_reserved_unless_the_user_approves():
    run([Reply(calls=[RESERVE]), Reply("OK")], approve=lambda *_: False)
    assert "TRI-1" not in desk.reservations
    run([Reply(calls=[RESERVE]), Reply("OK")], approve=lambda *_: True)
    assert desk.reservations["TRI-1"] == [(DAY, DAY, "Sam")]


def test_an_item_cannot_be_reserved_twice_or_for_too_long():
    with pytest.raises(ValueError, match="already reserved"):
        desk.reserve("CAM-1", DAY, DAY, "Sam")
    with pytest.raises(ValueError, match="longer than"):
        desk.reserve("TRI-1", DAY, date(2027, 2, 20), "Sam")


def test_two_mcp_servers_work_as_one_toolbox():
    async def go():
        servers = {"desk": desk_server.server, "calendar": calendar_server.server}
        async with McpToolbox(servers) as toolbox:
            names = [d["function"]["name"] for d in toolbox.definitions]
            assert "desk__reserve" in names and "calendar__weekday" in names
            assert "Monday" in await toolbox.call("calendar__weekday", {"day": "2027-02-08"})
            with pytest.raises(ToolError, match="find_equipment"):
                days = {"first_day": "2027-02-08", "last_day": "2027-02-08"}
                await toolbox.call("desk__check_availability", {"item_id": "X", **days})

    asyncio.run(go())


def test_the_server_has_a_resource_and_a_prompt():
    async def go():
        async with Client(desk_server.server) as client:
            policy = await client.read_resource("desk://policy")
            assert "7 days" in policy.contents[0].text
            prompt = await client.get_prompt("plan_a_shoot", {"project": "a cooking show"})
            assert "cooking show" in prompt.messages[0].content.text

    asyncio.run(go())
