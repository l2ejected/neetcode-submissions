func twoSum(nums []int, target int) []int {
    m := make(map[int]int)
	var res []int
	for idx, n := range nums {
		fmt.Println(idx, n)
		if i, ok := m[target-n]; ok {
			return []int{i, idx}
		} else {
			m[n] = idx
		}
	}
	return res
}
