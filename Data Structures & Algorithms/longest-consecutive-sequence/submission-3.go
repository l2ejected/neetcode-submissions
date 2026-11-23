func longestConsecutive(nums []int) int {
	num_map := make(map[int]bool)
	for _, num := range nums {
		if _, ok := num_map[num]; !ok {
			num_map[num] = true
		}
	}
	curr_max := 0
	for num := range num_map {
		if _, ok := num_map[num-1]; !ok {
			num_max := 1
			for {
				num = num + 1
				if _, exist := num_map[num]; exist {
					num_max += 1
				} else {
					if num_max > curr_max {
						curr_max = num_max
					}
					break
				}
			}
		}
	}
	return curr_max
}
