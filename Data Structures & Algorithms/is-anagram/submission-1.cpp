class Solution {
public:
    bool isAnagram(string s, string t) {
        std::unordered_map<char, int> freq;
        
        if (s.size() != t.size()) return false;
        
        for (char c : s) freq[c] += 1;
        for (char c : t) {
            freq[c] -= 1;
            if (freq[c] < 0) return false;
        }

        return true;
    }
};
