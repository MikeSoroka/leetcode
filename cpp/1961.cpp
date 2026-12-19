class Solution {
public:
    bool isPrefixString(string s, vector<string>& words) {
        std::stringstream ss;
        int cur_len = 0;

        for (std::string word : words) {
            cur_len += word.size();
            ss << word;

            if (cur_len > s.size()) return false;
            else if (cur_len == s.size() && ss.str() == s) return true;
        }

        return false;
    }
};