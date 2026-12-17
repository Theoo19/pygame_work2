from pygame import mixer

__all__ = ["AssetLoader", "Sounds"]


class AssetLoader:
    """A dictionary of assets: set a name to a file path, get back the asset loaded from it.

    The file is loaded the first time it is used, so paths can be set before the display exists.
    """

    def __init__(self, load_asset):
        self._load_asset = load_asset
        self._paths = {}
        self._assets = {}

    def __setitem__(self, name, path):
        self._paths[name] = path
        self._assets.pop(name, None)

    def __getitem__(self, name):
        if name not in self._assets:
            self._assets[name] = self._load_asset(self._paths[name])
        return self._assets[name]

    def __contains__(self, name): return name in self._paths


Sounds = AssetLoader(mixer.Sound)
