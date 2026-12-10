class Solution {
public:
    int characterReplacement(string s, int k) {
        std::vector<int> freq(26, 0);
        int n{static_cast<int>(s.size())};
        int ans{0};
        int maxFreq{0};
        int currLen{0};
        int left{0};

        for (int right = 0; right < n; right++) {
            int idx = s[right] - 'A';
            ++freq[idx];

            currLen = right - left + 1;
            maxFreq = std::max(maxFreq, freq[idx]);

            if (currLen > maxFreq + k) {
                --freq[s[left]-'A'];
                ++left;
                continue;
            }

            ans = std::max(ans, currLen);
        }

        return ans;
    }
};
