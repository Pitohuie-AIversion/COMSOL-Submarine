from itertools import islice

from pycomsol.config_parser import PyComsolConfig
from pycomsol.scripts.batch_runner import generate_combinations, iter_configs


def test_independent_configs_preserve_parameters_and_order():
    cfg = PyComsolConfig(logging={}, parameters={"x": [1, 2], "y": ["a", "b"], "z": 3})
    tasks = list(iter_configs(cfg))
    assert [task.parameters.model_dump() for task in tasks] == [
        {"x": x, "y": y, "z": 3} for x in (1, 2) for y in ("a", "b")
    ]
    assert cfg.parameters.x == [1, 2]
    assert tasks[0].parameters is not tasks[1].parameters


def test_product_edges_and_lazy_iteration():
    assert generate_combinations({}) == [{}]
    assert generate_combinations({"x": []}) == []
    cfg = PyComsolConfig(logging={}, parameters={f"x{i}": [0, 1] for i in range(32)})
    assert [c.parameters.x31 for c in islice(iter_configs(cfg), 2)] == [0, 1]
