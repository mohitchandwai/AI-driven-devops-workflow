# ai-review-script.py
import sys
import os

print("--- AI Code Review Initiated ---")

# Simulate checking a specific file for a known quality issue
target_file = 'app/logic.py'

if not os.path.exists(target_file):
    print(f"ERROR: Target file {target_file} not found.")
    sys.exit(1)

with open(target_file, 'r') as f:
    content = f.read()

# AI Check: Look for the hardcoded '0.1' in the 'price > 100' block
if "final_price = price - (price * 0.1)" in content:
    print("AI FLAG: High-severity style/logic issue found: Hardcoded '0.1' value detected for >100 price logic.")
    print("AI RATING: CRITICAL - FAILING BUILD.")
    # Exit code 1 immediately fails the CI pipeline step
    sys.exit(1) 
else:
    print("AI RATING: PASS. No critical issues detected in modified code.")
    sys.exit(0) # Exit code 0 means success
