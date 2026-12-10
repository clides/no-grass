class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        std::unordered_map<int, int> idxMap;

        for (int i = 0; i < nums.size(); i++) {
            int difference = target - nums[i];

            if (idxMap.contains(difference)) return {idxMap[difference], i};
            idxMap[nums[i]] = i;
        }

        return {0, 0};
    }
};
