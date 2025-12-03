# Original list
colors = ["red", "green", "blue", "yellow"]

# Update two elements
colors[1] = "purple"   # replaces "green"
colors[3] = "orange"   # replaces "yellow"
print(colors)

"***********************************************************"
# Original list
colors = ["red", "green", "blue", "yellow"]

# Update two elements at once
colors[1:3] = ["purple", "cyan"]  # replaces "green" and "blue"

print(colors)