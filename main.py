
from House_Analysis import (
    load_data,
    clean_data,
    analyze_data,
    visualize_data,
    final_summary
)

# Step 1: Load Dataset
data = load_data()

# Step 2: Clean Dataset
data = clean_data(data)

# Step 3: Analyze Dataset
analyze_data(data)

# Step 4: Create Visualizations
visualize_data(data)

# Step 5: Display Final Summary
final_summary(data)
