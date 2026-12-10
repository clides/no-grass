class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        if (nums.size() == 0) return 0;
        std::unordered_set<int> uniq(nums.begin(), nums.end());

        int maxLen = 1;
        for (int n : uniq) {
            int currLen = 1;

            if (!uniq.contains(n-1)) {
                int next = n+1;
                while (uniq.contains(next)) {
                    ++currLen;
                    ++next;
                }

                maxLen = std::max(maxLen, currLen);
            }
        }

        return maxLen;
    }
};
