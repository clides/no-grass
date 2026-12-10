class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        std::unordered_map<std::string, std::vector<std::string>> m;

        for (string& s : strs) {
            string count(26, '0');
            for (char c : s) {
                ++count[c - 'a'];
            }
            m[count].emplace_back(s);
        }

        std::vector<std::vector<std::string>> final;
        for (auto &[c, v] : m) final.emplace_back(v);

        return final;
    }
};
