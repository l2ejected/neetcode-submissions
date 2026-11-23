func isValidSudoku(board [][]byte) bool {
	rows := make([]map[byte]bool, 9)
	cols := make([]map[byte]bool, 9)
	for i := 0; i < 9; i++ {
		rows[i] = make(map[byte]bool)
		cols[i] = make(map[byte]bool)
	}
	grid := make([][]map[byte]bool, 3)
	for i := range grid {
    	grid[i] = make([]map[byte]bool, 3)
    	for j := range grid[i] {
        	grid[i][j] = make(map[byte]bool)
    	}
	}

	for i, r := range board {
		for j, _ := range r {
			element := board[i][j]
			if string(element) == "." {
				continue
			}
			row := rows[i]
			if _, ok := row[element]; ok {
				return false
			} else {
				row[element] = true
			}
			col := cols[j]
			if _, ok := col[element]; ok {
				return false
			} else {
				col[element] = true
			}
			box := grid[i/3][j/3]
			// fmt.Println("i:", i, "j:", j,  "(", i/3, ",", j/3, ")")
			if _, ok := box[element]; ok {
				return false
			} else {
				box[element] = true
			}
		}
	}
	return true
}
