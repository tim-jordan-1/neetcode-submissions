class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        freshFruits = set()
        rottenFruits = []
        res = 0

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 1:
                    freshFruits.add((row,col))
                elif grid[row][col] == 2:
                    rottenFruits.append((row,col))
        
        prev_len = len(freshFruits) + 1
        while len(freshFruits) > 0 and len(freshFruits) < prev_len:
            prev_len = len(freshFruits)

            for i in range(len(rottenFruits)):
                row, col = rottenFruits[i]
                down = (row+1, col)
                up = (row-1, col)
                right = (row, col+1)
                left = (row, col-1)

                if down in freshFruits:
                    freshFruits.remove(down)
                    rottenFruits.append(down)
                if up in freshFruits:
                    freshFruits.remove(up)
                    rottenFruits.append(up)
                if right in freshFruits:
                    freshFruits.remove(right)
                    rottenFruits.append(right)
                if left in freshFruits:
                    freshFruits.remove(left)
                    rottenFruits.append(left)
            res += 1
        return res if len(freshFruits) < prev_len else -1



