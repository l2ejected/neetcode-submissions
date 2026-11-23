func groupAnagrams(strs []string) [][]string {
	// key   = array of ints, representing the char count of each anagram/word
	// value = array of str that have same matching char count
	groups := make(map[[26]int][]string)
	for _, str := range strs {
		var chars [26]int
		for _, c := range str {
			// because c is ascii value instead of char
			// c-"a" returns index of respective character, a=0, b=1
			chars[c-'a']++
		}
		groups[chars] = append(groups[chars], str)
	}
	var res [][]string
	for _, v := range groups {
		res = append(res, v)
	}
	return res
}
