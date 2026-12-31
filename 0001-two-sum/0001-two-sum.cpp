class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        unordered_map<int, int> seen;
        int i=0;
        for(int x : nums){
            int diff=target - x;
                if (seen.count(diff)) return {seen[diff], i};
            
            seen[x]=i;
            i++;
        }
        return {};
    }
};