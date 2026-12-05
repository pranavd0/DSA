class Solution {
public:
    string resultingString(string s) {
        string ans;

        for (char ch : s) {
            if (!ans.empty() &&
                (abs(ans.back() - ch) == 1 ||
                 abs(ans.back() - ch) == 25)) {
                ans.pop_back();
            }
            else {
                ans.push_back(ch);
            }
        }

        return ans;
    }
};
