/*
 * Platform: GeeksforGeeks
 * Problem: Count Odd and Even
 * URL: https://www.geeksforgeeks.org/problems/count-odd-even/1
 * Language: C++
 * Difficulty: Easy
 * Topics: Expected Complexities, Topic Tags, Arrays, Related Articles, Count Number Even Odd Elements Array
 * Runtime: N/A
 * Memory: N/A
 * Synced: 2026-11-29T07:42:27.918Z
 */

class Solution {
  public:
    pair<int, int> countOddEven(vector<int> &Arr) {
        // code here
        int iCnt = 0;
        int iCountEven = 0;
        int iCountOdd = 0;

        for(iCnt = 0; iCnt < Arr.size(); iCnt++)
        {
            if(Arr[iCnt] % 2 == 1)
            {
                iCountOdd++;
            }
            else
            {
                iCountEven++;
            }
        }
        
        pair<int, int> p;

        p.first = iCountOdd;
        p.second = iCountEven;
        
        return p;
    }
};
