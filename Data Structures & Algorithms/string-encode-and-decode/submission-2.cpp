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
            std::string curr{};

            while (s[i] != '#') {
                curr += s[i];
                ++i;
            }

            int length = std::stoi(curr);
            decoded.emplace_back(s.substr(i+1, length));
            i = i + 1 + length;
        }

        return decoded;
    }
};
