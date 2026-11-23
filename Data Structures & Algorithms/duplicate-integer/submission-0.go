func hasDuplicate(nums []int) bool {
	exists := make(map[int]bool)
    for _, num := range nums {
		if _, exist := exists[num]; !exist {
			exists[num] = true
		} else {
			return true
		}
	}
	return false
}
