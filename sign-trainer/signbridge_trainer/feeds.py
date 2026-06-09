from __future__ import annotations

from dataclasses import asdict

from .library import load_feed_handles


class FeedRegistry:
    """Lookup layer between Project B libraries and concrete input/output feeds."""

    def __init__(self) -> None:
        self._feeds = {feed.id: feed for feed in load_feed_handles()}

    def get(self, feed_id: str):
        return self._feeds[feed_id]

    def list_inputs(self) -> list[dict[str, object]]:
        return [asdict(feed) for feed in self._feeds.values() if feed.direction == "input"]

    def list_outputs(self) -> list[dict[str, object]]:
        return [asdict(feed) for feed in self._feeds.values() if feed.direction == "output"]


def describe_bridge(input_feed_id: str, output_feed_id: str) -> dict[str, object]:
    registry = FeedRegistry()
    input_feed = registry.get(input_feed_id)
    output_feed = registry.get(output_feed_id)
    return {
        "input": asdict(input_feed),
        "output": asdict(output_feed),
        "bridge": f"{input_feed.protocol} -> trainer -> {output_feed.protocol}",
    }
