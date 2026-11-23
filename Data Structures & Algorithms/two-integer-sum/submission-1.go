func twoSum(nums []int, target int) []int {
    m := make(map[int]int)
	for idx, n := range nums {
		if i, ok := m[target-n]; ok {
			return []int{i, idx}
		} else {
			m[n] = idx
		}
	}
	return []int{}
}
