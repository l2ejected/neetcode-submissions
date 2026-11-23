func topKFrequent(nums []int, k int) []int {
	num_map := make(map[int]int)
	for _, num := range nums {
		if _, ok := num_map[num]; ok {
			num_map[num] += 1
		} else {
			num_map[num] = 1
		}
	}
	var tmp_arr [][]int
	for num, count := range num_map {
		tmp := []int{}
		for i := 0; i < count; i++ {
			tmp = append(tmp, num)
		}
		tmp_arr = append(tmp_arr, tmp)
	}
	
	sort.Slice(tmp_arr, func(i, j int) bool {
		return len(tmp_arr[i]) > len(tmp_arr[j])
	})

	var res []int
	for i := 0; i < k; i++ {
		res = append(res, tmp_arr[i][0])
	}
	return res
}

