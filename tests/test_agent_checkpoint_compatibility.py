"""Exercise the agent persistence paths used by the backend dependency set."""

import pytest
from langgraph.store.sqlite import SqliteStore

from mcp_bridge.agent.langchain_scaffolding import build_agent_graph, create_initial_agent_state


def _graph(path):
    return build_agent_graph(
        planner_node=lambda state: state,
        tool_selection_node=lambda state: state,
        confirmation_node=lambda state: {},
        tool_execution_node=lambda state: state,
        response_synthesis_node=lambda state: {**state, "last_tool_result": "checkpoint-tested"},
        checkpointer_path=str(path) if path else None,
    )


@pytest.mark.parametrize("sqlite", [False, True])
def test_graph_checkpoint_roundtrip(tmp_path, sqlite):
    path = tmp_path / "checkpoint.sqlite" if sqlite else None
    graph = _graph(path)
    config = {"configurable": {"thread_id": "maintenance-checkpoint-test"}}
    try:
        result = graph.invoke(create_initial_agent_state(), config)
        assert result["last_tool_result"] == "checkpoint-tested"
        if path:
            graph.checkpointer.conn.close()
            graph = _graph(path)
        assert graph.get_state(config).values["last_tool_result"] == "checkpoint-tested"
        assert graph.invoke(None, config)["last_tool_result"] == "checkpoint-tested"
    finally:
        if path:
            graph.checkpointer.conn.close()


def test_sqlite_store_json_roundtrip(tmp_path):
    # The store uses a separate JSON path from the checkpoint saver.
    path = str(tmp_path / "store.sqlite")
    namespace = ("agent", "checks")
    payload = {"notes": ["μg", None], "confirmed": False, "attempts": 2}
    with SqliteStore.from_conn_string(path) as store:
        store.setup()
        store.put(namespace, "record", payload)
    with SqliteStore.from_conn_string(path) as store:
        store.setup()
        assert store.get(namespace, "record").value == payload
