/*
 * Platform: GeeksforGeeks
 * Problem: Palindrome Array
 * URL: https://www.geeksforgeeks.org/problems/perfect-arrays4645/1
 * Language: C++
 * Difficulty: Easy
 * Topics: Arrays
 * Runtime: 0.31 s
 * Memory: N/A
 * Synced: 2026-11-29T07:24:37.018Z
 */

class Solution {
  public:
    bool isPalindrome(vector<int> &Arr) 
    {
        
        int *iStart = NULL;
        int *iEnd = NULL;
        bool bFlag = false;
    
        bFlag = true;
        iStart = &Arr[0];
        iEnd = &Arr[Arr.size() - 1];
        while(iStart < iEnd)
        {
            if(*iStart != *iEnd)
            {
                bFlag = false;
                break;
            }
            iStart++;
            iEnd--;
        }
    
        return bFlag;
    
    }
};
