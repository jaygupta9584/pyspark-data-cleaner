from __future__ import annotations

from ..plugins.base_plugin import BasePlugin


class PluginRegistry:

    _plugins = {}

    @classmethod
    def register(cls, plugin: BasePlugin):
        cls._plugins[plugin.name] = plugin

    @classmethod
    def get(cls, name: str):
        return cls._plugins.get(name)

    @classmethod
    def all(cls):
        return cls._plugins