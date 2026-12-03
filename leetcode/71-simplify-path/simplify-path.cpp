class Solution {
public:
    string simplifyPath(string path) {
        vector<string> st;
        string temp;
        stringstream ss(path);

        while (getline(ss, temp, '/')) {
            if (temp == "" || temp == ".")
                continue;

            if (temp == "..") {
                if (!st.empty())
                    st.pop_back();
            }
            else {
                st.push_back(temp);
            }
        }

        string ans;

        for (const string &s : st) {
            ans += "/" + s;
        }

        return ans.empty() ? "/" : ans;
    }
};
