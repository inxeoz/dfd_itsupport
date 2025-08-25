from graphviz import Digraph

# Create directed graph
dot = Digraph(comment='Internal User Ticket Workflow', format='png')
dot.attr(rankdir='TB', size='8.27,11.69!', dpi='300')  # A4 top-to-bottom

# Nodes representing stages
dot.node('A', 'Ticket Created by User', shape='box', style='filled', color='lightblue')
dot.node('B', 'Visible in Main Table', shape='box', style='filled', color='lightyellow')
dot.node('C', 'Assigned to Support', shape='box', style='filled', color='lightgreen')
dot.node('D', 'Visible in Kanban', shape='box', style='filled', color='orange')
dot.node('E', 'Work Scheduled / Gantt', shape='box', style='filled', color='lightpink')
dot.node('F', 'Resolved / Closed', shape='box', style='filled', color='lightgrey')
dot.node('G', 'Notifications / Updates', shape='note', style='filled', color='lightcyan')

# Workflow edges
dot.edge('A', 'B', label='Ticket appears in Main Table')
dot.edge('B', 'C', label='Assigned to agent')
dot.edge('C', 'D', label='Status reflected in Kanban')
dot.edge('C', 'E', label='Tasks scheduled in Gantt')
dot.edge('D', 'F', label='Ticket resolved / moved to Done')
dot.edge('E', 'F', label='Task completed in Gantt updates status')
dot.edge('F', 'A', label='Feedback / follow-up', style='dotted')

# Parallel notifications
dot.edge('A', 'G', style='dashed')
dot.edge('B', 'G', style='dashed')
dot.edge('C', 'G', style='dashed')
dot.edge('F', 'G', style='dashed')

# Render diagram
dot.render('internal_user_ticket_workflow', view=True)
