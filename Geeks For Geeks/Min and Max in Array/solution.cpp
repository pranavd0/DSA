/*
 * Platform: GeeksforGeeks
 * Problem: Min and Max in Array
 * URL: https://www.geeksforgeeks.org/problems/find-minimum-and-maximum-element-in-an-array4428/1
 * Language: C++
 * Difficulty: Easy
 * Topics: NPCI, Arrays
 * Runtime: N/A
 * Memory: N/A
 * Synced: 2026-11-29T07:19:01.763Z
 */

class Solution {
  public:
    vector<int> getMinMax(vector<int> &Arr) {
        // code here
        int iMin = 0, iMax= 0, iCnt = 0;

        for(iCnt = 0, iMax = Arr[0], iMin = Arr[0]; iCnt < Arr.size(); iCnt++)
        {
            if(Arr[iCnt] > iMax)
            {
                iMax = Arr[iCnt];
            }

            if(Arr[iCnt] < iMin)
            {
                iMin = Arr[iCnt];
            }
        }
        
        vector<int> v;     

        v.push_back(iMin);  
        v.push_back(iMax);  
        
        return v;
    }
};
