class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        std::unordered_map<std::string, std::vector<std::string>> m;

        for (int i = 0; i < strs.size(); i++) {
            std::string copy{strs[i]};
            std::sort(copy.begin(), copy.end());
            m[copy].emplace_back(strs[i]);
        }

        std::vector<std::vector<std::string>> final;
        for (auto &[c, v] : m) final.emplace_back(v);

        return final;
    }
};
