from graphviz import Digraph

# Create directed graph
dot = Digraph(comment='monday.com IT Support Workflow', format='png')
dot.attr(rankdir='TB', size='8.27,11.69!', dpi='300')  # A4 top-to-bottom

# Define nodes with shapes and colors
dot.node('A', 'Ticket Submission', shape='box', style='filled', color='lightblue')
dot.node('B', 'Ticket Triage', shape='diamond', style='filled', color='lightgoldenrod')
dot.node('C1', 'Assign to Level 1 Support', shape='box', style='filled', color='lightgreen')
dot.node('C2', 'Assign to Level 2 Support', shape='box', style='filled', color='lightgreen')
dot.node('D', 'Issue Resolution', shape='box', style='filled', color='lightpink')
dot.node('E', 'Testing & Verification', shape='box', style='filled', color='lightyellow')
dot.node('F', 'Closure & Feedback', shape='box', style='filled', color='lightgrey')
dot.node('G', 'Escalation', shape='diamond', style='filled', color='orange')
dot.node('H', 'Notify User / Automation', shape='note', style='filled', color='lightcyan')

# Define edges (workflow)
dot.edge('A', 'B', label='New ticket submitted')
dot.edge('B', 'C1', label='Low priority')
dot.edge('B', 'C2', label='High priority / Complex')
dot.edge('C1', 'D')
dot.edge('C2', 'D')
dot.edge('D', 'E')
dot.edge('E', 'F')
dot.edge('D', 'G', label='Issue unresolved', style='dashed')
dot.edge('G', 'C2', label='Escalate to Level 2')
dot.edge('F', 'A', label='Feedback loops back', style='dotted')

# Parallel notifications / automation
dot.edge('C1', 'H', style='dashed')
dot.edge('C2', 'H', style='dashed')
dot.edge('D', 'H', style='dashed')
dot.edge('F', 'H', style='dashed')

# Render the diagram
dot.render('monday_it_support_workflow', view=True)
