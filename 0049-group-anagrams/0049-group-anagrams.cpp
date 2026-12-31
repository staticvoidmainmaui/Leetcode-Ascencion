class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        vector<vector<string>> result;

        unordered_map<string,vector<string>> m;

        for(auto x : strs) {
            string sortedKey=x;
            sort(sortedKey.begin(), sortedKey.end());
            m[sortedKey].push_back(x); //{string, vector.pushback(string)} for {string, char} , its m[string] += char
        }
    
        for(auto &x : m){
            result.push_back(move(x.second));
        } 
        return result;

    }
};

// for(int i=0; i< strs.length()){
//             int len= strs[i].length();
//             for(int j=0; j<len; i++){
//                   if ()
//             }
          
//         } 