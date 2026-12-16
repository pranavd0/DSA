/*
 * Platform: GeeksforGeeks
 * Problem: K-th Missing in Natural Numbers
 * URL: https://www.geeksforgeeks.org/problems/k-th-missing-element-in-natural-numbers/1
 * Language: Java
 * Difficulty: Medium
 * Topics: Arrays, Sorting
 * Runtime: 0.59 s
 * Memory: N/A
 * Synced: 2026-12-16T06:35:31.139Z
 */

class Solution {
    public int findKthSmall(int[] arr, int k) 
    {
        Arrays.sort(arr);
        
        for(int i = 0; i<arr.length; i++)
        {
            if(arr[i]<=k)
            {
                k++;
            }
        }
        
        return k;
        
    }
}
