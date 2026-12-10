class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int minPrice = INT_MAX;
        int ans = 0;

        for (int price : prices) {
            if (price < minPrice) minPrice = price;
            else ans = std::max(ans, price - minPrice);
        }

        return ans;
    }
};
