#!/usr/bin/env python3
"""
Generate predictions for support_tickets.csv using Claude API.
Run this once to produce output.csv and log.txt.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

# Re-use the main agent
from agent import run_agent

if __name__ == "__main__":
    input_path = os.path.join(os.path.dirname(__file__), "..", "support_tickets", "support_tickets.csv")
    output_path = os.path.join(os.path.dirname(__file__), "..", "output.csv")
    log_path = os.path.join(os.path.dirname(__file__), "..", "log.txt")
    run_agent(input_path, output_path, log_path)
