class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        if(nums.size() == 0){
            return 0;
        }
        std::sort(nums.begin(), nums.end());
        int currentRes = 1;
        int maxRes = 1;
        for(int i = 1; i < nums.size(); ++i){
            if(nums[i] == nums[i - 1]){
                continue;
            } else if(nums[i] == nums[i - 1] + 1){
                currentRes += 1;
            } else {
                maxRes = std::max(maxRes, currentRes);
                currentRes = 1;
            }
            
            
        }
        return std::max(maxRes, currentRes);
    }
};

