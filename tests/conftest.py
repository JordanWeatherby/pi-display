import sys
import os
from unittest.mock import MagicMock

# Set environment variable to indicate that tests are running
os.environ["PYTEST_RUNNING"] = "true"

# Mock hardware-specific modules
sys.modules["RPi"] = MagicMock()
sys.modules["RPi.GPIO"] = MagicMock()
sys.modules["spidev"] = MagicMock()
sys.modules["Jetson"] = MagicMock()
sys.modules["Jetson.GPIO"] = MagicMock()
