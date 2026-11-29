/*
 * Platform: GeeksforGeeks
 * Problem: Sum of Array
 * URL: https://www.geeksforgeeks.org/problems/sum-all-array-elements/1
 * Language: C++
 * Difficulty: Easy
 * Topics: Arrays
 * Runtime: 0.05 s
 * Memory: N/A
 * Synced: 2026-11-29T07:34:17.717Z
 */

class Solution {
  public:
    int arraySum(vector<int>& Arr) {
        // code here
        int iCnt = 0;
        int iSum = 0;

        for(iCnt = 0; iCnt < Arr.size(); iCnt++)
        {
            iSum += Arr[iCnt];
        }

        return iSum;
    }
};
