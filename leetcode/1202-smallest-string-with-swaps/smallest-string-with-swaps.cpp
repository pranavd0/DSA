class Solution {
public:
    vector<int> parent, size;

    int find(int x) {
        if (parent[x] == x)
            return x;

        return parent[x] = find(parent[x]);
    }

    void unite(int a, int b) {
        a = find(a);
        b = find(b);

        if (a == b)
            return;

        if (size[a] < size[b])
            swap(a, b);

        parent[b] = a;
        size[a] += size[b];
    }

    string smallestStringWithSwaps(string s, vector<vector<int>>& pairs) {
        int n = s.size();

        parent.resize(n);
        size.resize(n, 1);

        iota(parent.begin(), parent.end(), 0);

        for (auto &p : pairs)
            unite(p[0], p[1]);

        vector<string> groups(n);

        for (int i = 0; i < n; i++)
            groups[find(i)].push_back(s[i]);

        for (auto &g : groups)
            sort(g.rbegin(), g.rend());

        for (int i = 0; i < n; i++) {
            int root = find(i);

            s[i] = groups[root].back();
            groups[root].pop_back();
        }

        return s;
    }
};
