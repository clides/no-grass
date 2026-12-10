class Solution {
public:
    string minWindow(string s, string t) {
        int n = s.size();
        if (t.size() > s.size()) return "";

        std::unordered_map<char, int> freq;
        for (char c : t) ++freq[c];

        std::string ans{};
        int left{0};
        int remaining{static_cast<int>(t.size())};
        for (int right = 0; right < n; right++) {
            char c = s[right];
            if (freq.contains(c)) {
                --freq[c];
                if (freq[c] >= 0) --remaining;
            }

            while (remaining == 0) {
                if (ans.empty() || right - left + 1 < static_cast<int>(ans.size())) {
                    ans = s.substr(left, right-left+1);
                }
                if (freq.contains(s[left])) {
                    ++freq[s[left]];
                    if (freq[s[left]] > 0) ++remaining;
                }
                ++left;
            }
        }

        return ans;
    }
};
