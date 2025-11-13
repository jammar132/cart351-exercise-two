import os
import importlib.util

# Path to exercise-two.py (name stays as-is)
BASE_DIR = os.path.dirname(__file__)
EX2_PATH = os.path.join(BASE_DIR, "exercise-two.py")

# Dynamically load exercise-two.py as a module called "ex2"
spec = importlib.util.spec_from_file_location("ex2", EX2_PATH)
ex2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ex2)

# ex2.app is the Flask app defined inside exercise-two.py
app = ex2.app
