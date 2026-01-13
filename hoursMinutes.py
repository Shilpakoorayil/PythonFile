# Take total minutes as input
total_minutes = int(input("Enter total minutes: "))

# Convert using // and %
hours = total_minutes // 60
minutes = total_minutes % 60

# Output
print("Hours:", hours)
print("Remaining Minutes:", minutes)
