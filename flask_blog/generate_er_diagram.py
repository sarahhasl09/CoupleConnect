from graphviz import Digraph

# Create a new directed graph
dot = Digraph(comment='ER Diagram for Flask Blog Application')

# Define the nodes for each entity
dot.node('User', 'User\nid\nusername\nemail\nimage_file\npassword_hash')
dot.node('Post', 'Post\nid\ntitle\ndate_posted\ncontent\nuser_id\nblog_id')
dot.node('Blog', 'Blog\nid\ntitle')
dot.node('Image', 'Image\nid\nimage_file\npost_id')
dot.node('User_Blog', 'User_Blog\nuser_id\nblog_id')  # Intermediary table for the many-to-many relationship

# Define the relationships
dot.edge('User', 'Post', label='1-to-many')
dot.edge('User', 'User_Blog', label='1-to-many')
dot.edge('Blog', 'User_Blog', label='1-to-many')
dot.edge('Blog', 'Post', label='1-to-many')
dot.edge('Post', 'Image', label='1-to-many')

# Save the diagram
output_path = 'er_diagram'
dot.render(output_path, format='png')

print("ER diagram saved as 'er_diagram.png'")
