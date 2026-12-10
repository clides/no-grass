class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        std::unordered_map<int, int> freqMap;
        for (int n : nums) ++freqMap[n];

        std::vector<std::vector<int>> bucket(nums.size());
        for (auto &[n, freq] : freqMap) bucket[freq-1].emplace_back(n);

        std::vector<int> result;
        for (int i = bucket.size()-1; i >= 0 && result.size() < k; i--) {
            for (int n : bucket[i]) result.emplace_back(n);
        }

        return result;
    }
};
