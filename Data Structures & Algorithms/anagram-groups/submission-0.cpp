class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        unordered_map<std::string, std::vector<std::string>> seen;

        for(int i = 0; i < strs.size(); ++i){
            std::string s = strs[i];
            std::sort(s.begin(), s.end());

            seen[s].push_back(strs[i]);
        }

        std::vector<std::vector<std::string>> result;

        for(auto &pair : seen){
            result.push_back(pair.second);
        }

        return result;
    }
};
