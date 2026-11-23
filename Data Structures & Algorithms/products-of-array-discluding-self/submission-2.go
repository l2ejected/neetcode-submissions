func productExceptSelf(nums []int) []int {
	n := len(nums)
	output := make([]int, n)
	preceeding := make([]int, n)
	succeeding := make([]int, n)
	preceeding[0] = 1
	for i := 1; i < n; i++ {
		preceeding[i] = preceeding[i-1] * nums[i-1]
	}
	succeeding[n-1] = 1
	for i := n-2; i >= 0; i-- {
		succeeding[i] = succeeding[i+1] * nums[i+1]
	}
	for i := 0; i < n; i++ {
		output[i] = preceeding[i] * succeeding[i]
	}
	return output
}