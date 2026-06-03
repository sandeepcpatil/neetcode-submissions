class Solution {
    /**
     * @param {number[]} nums
     * @return {boolean}
     */
    hasDuplicate(nums) {
        let count = {}
        for (let each = 0; each < nums.length; each++) {
            count[nums[each]] = (count[nums[each]] || 0) + 1
        }
        for(const each in count){
            if(count[each] >= 2){
                return true
            }
        }
        return false
    }

}
