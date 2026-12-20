func findKthLargest(nums []int, k int) int {
    k = len(nums) - k

    var quickSelect func(int, int) int
    quickSelect = func(left, right int) int {
        pivot := nums[right]
        p := left //tracking the partition index

        // swapping all elements less than or equal to pivot to the left of the array
        for i := left; i < right; i++ {
            if nums[i] <= pivot{
                nums[i], nums[p] = nums[p], nums[i]
                p++
            }
        }
        // after the loop, p will be at the partition position, we need to swap the element with the pivot
        nums[p], nums[right] = nums[right], nums[p]
        

        if p < k {
            return quickSelect(p + 1, right)
        } else if p > k {
            return quickSelect(left, p-1)
        } else {
            return nums[p]
        }
    }
    return quickSelect(0, len(nums)-1)
}