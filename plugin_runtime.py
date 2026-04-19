import importlib.util
import os


class PluginRuntime:

    def __init__(self):
        self.plugins = {}

    def load_plugin(self, name, path):

        if not os.path.exists(path):
            raise ValueError("Plugin not found")

        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)

        if not hasattr(module, "Plugin"):
            raise ValueError("Invalid plugin")

        self.plugins[name] = module.Plugin()

    def run(self, name, event):

        plugin = self.plugins.get(name)

        if not plugin:
            return None

        try:
            return plugin.handle(event)
        except Exception as e:
            return {"error": str(e)}