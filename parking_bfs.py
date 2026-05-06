from collections import deque

# Function to find nearest parking slot using BFS
def find_nearest_slot(parking, start):
    rows = len(parking)
    cols = len(parking[0])
    
    visited = [[False for _ in range(cols)] for _ in range(rows)]
    
    queue = deque()
    queue.append((start[0], start[1], 0))  # (row, col, distance)
    
    visited[start[0]][start[1]] = True
    
    # Directions: up, down, left, right
    directions = [(-1,0), (1,0), (0,-1), (0,1)]
    
    while queue:
        x, y, dist = queue.popleft()
        
        # If empty slot found
        if parking[x][y] == 0:
            return (x, y, dist)
        
        # Explore neighbors
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            if 0 <= nx < rows and 0 <= ny < cols and not visited[nx][ny]:
                visited[nx][ny] = True
                queue.append((nx, ny, dist + 1))
    
    return None

# -------- USER INPUT --------
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

print("Enter parking grid (0 = Empty, 1 = Occupied):")

parking = []
for i in range(rows):
    row = list(map(int, input().split()))
    parking.append(row)

# User position
start_row = int(input("Enter starting row: "))
start_col = int(input("Enter starting column: "))
start_position = (start_row, start_col)

# Display Parking Grid
print("\nParking Grid:")
for row in parking:
    print(row)

# Find nearest slot
result = find_nearest_slot(parking, start_position)

# Output
if result:
    print("\nNearest Parking Slot Found at:", (result[0], result[1]))
    print("Distance:", result[2])
else:
    print("\nNo parking slot available")