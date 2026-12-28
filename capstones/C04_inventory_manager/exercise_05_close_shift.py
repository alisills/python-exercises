# C04 | Milestone 5 | close shift
# Reconcile the counter and prepare a closing report.
# Study: https://docs.python.org/3.12/library/stdtypes.html
# From the project root: python grader.py C04 05
# Read README.md for the shared input rules. Keep supplied data unchanged.
# Grading: close_shift(stock, movements, prices, limit). Return stock, reorder and value_cents in
#   one dictionary using final quantities. Reject the same invalid shifts as reconcile.
# Example arguments
#   [{"Pen":4,"Pad":2},[["Pen",-2],["Bag",3],["Pad",-2]],{"Pen":10,"Pad":25,"Bag":50},2] ->
#   {"stock":{"Pen":2,"Pad":0,"Bag":3},"reorder":["Pad","Pen"],"value_cents":170}

# TODO 1 - Implement close_shift(stock, movements, prices, limit) using the project requirements.


# Self-check: Compare your result with sample.json and try a different input.
# Keep local checks under a main guard.
