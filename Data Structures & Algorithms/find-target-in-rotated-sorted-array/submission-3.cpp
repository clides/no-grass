class Solution {
public:
    int search(vector<int>& nums, int target) {
        int n {static_cast<int>(nums.size())};
        int left {0};
        int right {n-1};
        
        while (left <= right) {
            int mid {left + (right - left) / 2};

            if (nums[mid] == target) return mid;
            else if (nums[mid] < nums[right]) { // right is sorted
                if (nums[mid] < target && target <= nums[right]) {
                    left = mid + 1;
                }
                else {
                    right = mid - 1;
                }
            }
            else { // left is sorted
                if (nums[mid] > target && target >= nums[left]) {
                    right = mid - 1;
                }
                else {
                    left = mid + 1;
                }
            }
        }

        return -1;
    }
};
