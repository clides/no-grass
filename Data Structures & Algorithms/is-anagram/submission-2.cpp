class Solution {
public:
    bool isAnagram(string s, string t) {        
        if (s.size() != t.size()) return false;
        
        std::unordered_map<char, int> freq;
        for (char c : s) freq[c] += 1;
        for (char c : t) {
            freq[c] -= 1;
            if (freq[c] < 0) return false;
        }

        return true;
    }
};
