class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range (9)]

        for i in range(9):
            for j in range(9):
                res = board[i][j]
                
                box = (i // 3) * 3 + j // 3
                if res == ".":
                    continue
                if res in rows[i] or res in cols[j] or res in boxes[box]:
                    return False
                
                rows[i].add(res)
                cols[j].add(res)
                boxes[box].add(res)
        
        return True