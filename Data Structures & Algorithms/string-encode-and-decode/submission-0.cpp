class Solution {
public:

    string encode(vector<string>& strs) {
        std::string encoded;

        for (auto &s : strs) {
            encoded += std::to_string(s.size());
            encoded += '#';
            encoded += s;
        }

        return encoded;
    }

    vector<string> decode(string s) {
        std::vector<std::string> decoded;
        
        int i = 0;
        while (i < s.size()) {
            int j = i;

            while (s[j] != '#') ++j;

            int length = std::stoi(s.substr(i, j-i));
            decoded.emplace_back(s.substr(j+1, length));
            i = j + 1 + length;
        }

        return decoded;
    }
};
