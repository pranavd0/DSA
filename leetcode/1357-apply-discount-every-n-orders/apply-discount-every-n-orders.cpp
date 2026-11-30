class Cashier {
    int n, discount, count = 0;
    unordered_map<int, int> mp;

public:
    Cashier(int n, int discount, vector<int>& products,
            vector<int>& prices) {

        this->n = n;
        this->discount = discount;

        for (int i = 0; i < products.size(); i++) {
            mp[products[i]] = prices[i];
        }
    }

    double getBill(vector<int> product, vector<int> amount) {
        double total = 0;

        for (int i = 0; i < product.size(); i++) {
            total += mp[product[i]] * amount[i];
        }

        count++;

        if (count == n) {
            total -= total * discount / 100.0;
            count = 0;
        }

        return total;
    }
};
