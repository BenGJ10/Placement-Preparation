"""Rebuild every subject's diagrams:  python3 tools/diagrams/build.py [module ...]"""
import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
ROOT = HERE.parent.parent
MODULES = ["cn_basics", "cn_lower_layers", "cn_upper_layers", "os_basics", "os_scheduling", "os_memory",
           "oop_basics", "oop_inheritance", "oop_polymorphism", "oop_design",
           "db_basics", "db_design", "db_sql", "db_tx", "db_scale",
           "dsa_arrays", "dsa_sorting", "dsa_linear", "dsa_trees", "dsa_graphs", "dsa_dp"]

for name in sys.argv[1:] or MODULES:
    mod = importlib.import_module(name)
    mod.build(ROOT / mod.SUBJECT_DIR)
    print(f"built {name} -> {mod.SUBJECT_DIR}")
