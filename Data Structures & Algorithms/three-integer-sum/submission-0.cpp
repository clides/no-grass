class Solution {
public:
    vector<vector<int>> threeSum(vector<int>& nums) {
        int n = nums.size();
        std::sort(nums.begin(), nums.end());
        std::vector<std::vector<int>> ans;

        int i = 0;
        while (i < n - 2) {
            int curr = nums[i];

            int left = i+1;
            int right = n-1;
            while (left < right) {
                int currSum = nums[left] + nums[right];
                if (currSum == -curr) {
                    ans.emplace_back(std::vector<int>{curr, nums[left], nums[right]});

                    ++left;
                    while (left < right && nums[left] == nums[left-1]) ++left;
                    --right;
                    while (left < right && nums[right] == nums[right+1]) --right;
                }
                else if (currSum < -curr) {
                    ++left;
                    while (left < right && nums[left] == nums[left-1]) ++left;
                }
                else {
                    --right;
                    while (left < right && nums[right] == nums[right+1]) --right;
                }
            }

            ++i;
            while (i < n - 2 && nums[i] == nums[i-1]) ++i;
        }

        return ans;
    }
};
