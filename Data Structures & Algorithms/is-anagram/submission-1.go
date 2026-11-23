func isAnagram(s string, t string) bool {
	first := make(map[string]int)
	second := make(map[string]int)
	for _, c := range s {
		str_c := string(c)
		if _, ok := first[str_c]; ok {
			first[str_c] += 1
		} else {
			first[str_c] = 1
		}
	}
	for _, c := range t {
		str_c := string(c)
		if _, ok := second[str_c]; ok {
			second[str_c] += 1
		} else {
			second[str_c] = 1
		}
	}
	if len(first) != len(second) {
		return false
	}
	for k, v := range first {
		if compare, ok := second[k]; !ok {
			return false
		} else if compare != v {
				return false
		}
	}
	return true
}
