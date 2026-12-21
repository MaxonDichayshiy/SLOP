#!/usr/bin/env python3
import sys
from slopchik.cli import main
sys.exit(main(["slop", "test"] + sys.argv[1:]))
