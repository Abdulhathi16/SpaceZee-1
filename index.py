def longestIncreasingPath(matrix):
    if not matrix or not matrix[0]:
        return 0

    m, n = len(matrix), len(matrix[0])

    
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    
    memo = [[0] * n for _ in range(m)]

    def dfs(row, col):
       
        if memo[row][col] != 0:
            return memo[row][col]

       
        max_len = 1

        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc

        
            if (
                0 <= new_row < m and
                0 <= new_col < n and
                matrix[new_row][new_col] > matrix[row][col]
            ):
                path_len = 1 + dfs(new_row, new_col)
                max_len = max(max_len, path_len)

       
        memo[row][col] = max_len
        return max_len


    longest_path = 0
    for i in range(m):
        for j in range(n):
            longest_path = max(longest_path, dfs(i, j))

    return longest_path


matrix = [
    [9, 9, 4],
    [6, 6, 8],
    [2, 1, 1]
]

print(longestIncreasingPath(matrix))  
