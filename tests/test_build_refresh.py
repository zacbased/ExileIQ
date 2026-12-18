from exileiq import pob_runtime


class FakeEngine:
    instances = []

    def __init__(self, config, *, use_subprocess):
        self.config = config
        self.use_subprocess = use_subprocess
        self.calls = []
        self.__class__.instances.append(self)

    def shutdown(self):
        self.calls.append("shutdown")

    def start(self):
        self.calls.append("start")

    def load_build(self, path, context):
        self.calls.append(("load_build", str(path), context))

    def get_build_info(self):
        self.calls.append("get_build_info")
        return {"build_name": "Refreshed Duelist", "level": 80}


def test_refresh_restarts_engine_and_reloads_saved_build(monkeypatch, tmp_path):
    FakeEngine.instances = []
    monkeypatch.setattr(pob_runtime, "Engine", FakeEngine)
    build = tmp_path / "duelist.xml"
    runtime = pob_runtime.Pob2Runtime(tmp_path / "pob", build)
    previous = FakeEngine(None, use_subprocess=True)
    runtime.engine = previous
    previous_cache = runtime.cache

    info = runtime.refresh_build()

    assert previous.calls == ["shutdown"]
    assert len(FakeEngine.instances) == 2
    refreshed = FakeEngine.instances[-1]
    assert refreshed.calls == [
        "start",
        ("load_build", str(build), "MAP"),
        "get_build_info",
    ]
    assert runtime.engine is refreshed
    assert runtime.cache is not previous_cache
    assert info["build_name"] == "Refreshed Duelist"


def test_refresh_can_recover_when_previous_worker_is_gone(monkeypatch, tmp_path):
    FakeEngine.instances = []
    monkeypatch.setattr(pob_runtime, "Engine", FakeEngine)
    runtime = pob_runtime.Pob2Runtime(tmp_path / "pob", tmp_path / "duelist.xml")

    info = runtime.refresh_build()

    assert runtime.engine is FakeEngine.instances[-1]
    assert info["level"] == 80
