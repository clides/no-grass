class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        std::vector<int> lastIndex(256, -1);
        int ans = 0;
        int start = 0;

        for (int end = 0; end < s.size(); end++) {
            char c = s[end];
            if (lastIndex[static_cast<int>(c)] >= start) {
                start = lastIndex[static_cast<int>(c)] + 1;
            }
            ans = std::max(ans, end-start+1);
            lastIndex[static_cast<int>(c)] = end;
        }

        return ans;
    }
};
