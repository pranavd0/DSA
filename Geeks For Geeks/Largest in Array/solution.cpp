/*
 * Platform: GeeksforGeeks
 * Problem: Largest in Array
 * URL: https://www.geeksforgeeks.org/problems/largest-element-in-array4009/1
 * Language: C++
 * Difficulty: Easy
 * Topics: Infosys, Oracle, Wipro, Morgan Stanley, Arrays
 * Runtime: 0.13 s
 * Memory: N/A
 * Synced: 2026-11-29T06:57:25.352Z
 */

int largest(int arr[], int n) 
{
    int iMax= 0, iCnt = 0;

    for(iCnt = 0, iMax = arr[0]; iCnt < n; iCnt++)
    {
        if(arr[iCnt] > iMax)
        {
            iMax = arr[iCnt];
        }
    }   
    
    return iMax;
}
