class Solution {
public:
    vector<int> productExceptSelf(vector<int>& nums) {
        int n = nums.size();
        std::vector<int> prefixProduct(n, 1);
        std::vector<int> suffixProduct(n, 1);

        for (int i = 1; i < n; i++) {
            prefixProduct[i] = prefixProduct[i-1] * nums[i-1];
        }

        for (int i = n-2; i >= 0; i--) {
            suffixProduct[i] = suffixProduct[i+1] * nums[i+1];
        }

        std::vector<int> ans(n, 0);
        for (int i = 0; i < n; i++) {
            ans[i] = prefixProduct[i] * suffixProduct[i];
        }

        return ans;
    }
};
