/*
 * Platform: GeeksforGeeks
 * Problem: Frequency of Element
 * URL: https://www.geeksforgeeks.org/problems/find-the-frequency/1
 * Language: C++
 * Difficulty: Easy
 * Topics: Google, STL
 * Runtime: 0.02 s
 * Memory: N/A
 * Synced: 2026-11-29T07:54:38.246Z
 */

class Solution {
  public:
    int findFrequency(vector<int> Arr, int x) 
    {
        int iCnt = 0;
        int iCount = 0;

        for(iCnt = 0; iCnt < Arr.size(); iCnt++)
        {
            if(Arr[iCnt] == x)
            {
                iCount++;
            }
        }

        return iCount;
        
    }
};
