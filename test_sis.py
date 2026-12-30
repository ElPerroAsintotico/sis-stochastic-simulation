from random import Random

from sis import Model


def test_extinction_is_absorbing_and_events_stop_at_horizon() -> None:
    model = Model()
    assert list(model.path(0, 50, Random(0))) == [(0, 0)]
    assert list(model.path(5, 0, Random(0))) == [(0, 5)]
    events = list(model.path(5, 20, Random(42)))
    assert len(events) > 1
    assert all(0 <= i <= model.size and t <= 20 for t, i in events)
    assert model.deterministic(5, 0) == 5
    assert model.deterministic(0, 10) == 0
    assert Model(beta=0.6).deterministic(5, 10) < 5
