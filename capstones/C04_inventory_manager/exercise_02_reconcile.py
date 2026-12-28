# C04 | Milestone 2 | reconcile
# Check that the counter could fulfill every request during a shift.
# Study: https://docs.python.org/3.12/library/stdtypes.html
# From the project root: python grader.py C04 02
# Read README.md for the shared input rules. Keep supplied data unchanged.
# Grading: reconcile(stock, movements). Apply movements in order to a copy and return final
#   stock. Raise ValueError as soon as any balance goes negative.
# Example arguments [{"Pen":4,"Pad":2},[["Pen",-2],["Bag",3],["Pad",-2]]] ->
#   {"Pen":2,"Pad":0,"Bag":3}

# TODO 1 - Implement reconcile(stock, movements) using the project requirements.


# Self-check: Compare your result with sample.json and try a different input.
# Keep local checks under a main guard.
