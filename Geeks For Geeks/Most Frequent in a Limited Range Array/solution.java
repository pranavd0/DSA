/*
 * Platform: GeeksforGeeks
 * Problem: Most Frequent in a Limited Range Array
 * URL: https://www.geeksforgeeks.org/problems/maximum-repeating-number4858/1
 * Language: Java
 * Difficulty: Easy
 * Topics: Accolite, Amazon, Arrays, Hash
 * Runtime: 0.24 s
 * Memory: N/A
 * Synced: 2026-12-16T05:31:50.697Z
 */

class Solution {
    public int maxRepeating(int k, int[] arr) 
    {
        
        int freq[] = new int[k];
        
        for(int i = 0; i< arr.length; i++)
        {
            freq[arr[i]]++;
        }
        
        int mostfreq = 0;
        
        for(int i = 0; i< freq.length; i++)
        {
            if(freq[i] > freq[mostfreq])
            {
                mostfreq=i;
            }
        }
        
        return mostfreq;
    }
}
