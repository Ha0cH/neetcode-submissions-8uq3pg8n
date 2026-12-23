func isUgly(n int) bool {
	if n <= 0 {
		return false
	}
	nums := []int{2, 3, 5}
	for _, num := range nums {
		for n % num == 0 {
			n = n / num
		}
	}
	return n == 1
}
