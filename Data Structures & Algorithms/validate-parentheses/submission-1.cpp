class Solution {
public:
    bool isValid(string s) {
        std::stack<char> st;
        std::unordered_map<char, char> m = {
            {')', '('},
            {']', '['},
            {'}', '{'}
        };

        for (char c : s) {
            if (c == '(' || c == '[' || c == '{') {
                st.push(c);
                continue;
            }
            
            if (st.empty()) return false;

            if (m[c] != st.top()) return false;

            st.pop();
        }

        return (st.empty()) ? true : false;
    }
};
