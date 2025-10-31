def is_sudoku_solved(sudoku):
   

    if len(sudoku) != 9:
        return False
    for row in sudoku:
        if len(row) != 9:
            return False
    
  
    for row in sudoku:
        if not is_valid_group(row):
            return False
    

    for col_idx in range(9):
        column = [sudoku[row_idx][col_idx] for row_idx in range(9)]
        if not is_valid_group(column):
            return False
    
   
    for block_row in range(3):
        for block_col in range(3):
            block = []
            for i in range(3):
                for j in range(3):
                    block.append(sudoku[block_row * 3 + i][block_col * 3 + j])
            if not is_valid_group(block):
                return False
    
    return True


def is_valid_group(group):
    
    for num in group:
        if not isinstance(num, int) or num < 1 or num > 9:
            return False
    
   
    return len(group) == len(set(group)) == 9



if __name__ == "__main__":
   
    valid_sudoku = [
        [5, 3, 4, 6, 7, 8, 9, 1, 2],
        [6, 7, 2, 1, 9, 5, 3, 4, 8],
        [1, 9, 8, 3, 4, 2, 5, 6, 7],
        [8, 5, 9, 7, 6, 1, 4, 2, 3],
        [4, 2, 6, 8, 5, 3, 7, 9, 1],
        [7, 1, 3, 9, 2, 4, 8, 5, 6],
        [9, 6, 1, 5, 3, 7, 2, 8, 4],
        [2, 8, 7, 4, 1, 9, 6, 3, 5],
        [3, 4, 5, 2, 8, 6, 1, 7, 9]
    ]
    

    invalid_sudoku = [
        [5, 3, 4, 6, 7, 8, 9, 1, 5],  
        [6, 7, 2, 1, 9, 5, 3, 4, 8],
        [1, 9, 8, 3, 4, 2, 5, 6, 7],
        [8, 5, 9, 7, 6, 1, 4, 2, 3],
        [4, 2, 6, 8, 5, 3, 7, 9, 1],
        [7, 1, 3, 9, 2, 4, 8, 5, 6],
        [9, 6, 1, 5, 3, 7, 2, 8, 4],
        [2, 8, 7, 4, 1, 9, 6, 3, 5],
        [3, 4, 5, 2, 8, 6, 1, 7, 9]
    ]
    
    print("Valid Sudoku test:", is_sudoku_solved(valid_sudoku))  
    print("Invalid Sudoku test:", is_sudoku_solved(invalid_sudoku)) 
