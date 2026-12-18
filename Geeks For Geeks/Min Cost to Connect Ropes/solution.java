/*
 * Platform: GeeksforGeeks
 * Problem: Min Cost to Connect Ropes
 * URL: https://www.geeksforgeeks.org/problems/minimum-cost-of-ropes-1587115620/1
 * Language: Java
 * Difficulty: Medium
 * Topics: Amazon, Microsoft, OYO Rooms, Goldman Sachs, Heap
 * Runtime: 0.9 s
 * Memory: N/A
 * Synced: 2026-12-18T15:17:01.561Z
 */

class Solution {
    public int minCost(int[] arr) {
        // code here
        int iCost = 0;
        
        PriorityQueue<Integer> pq = new PriorityQueue<>();
        
        for(int i = 0; i < arr.length; i++)
        {
            pq.add(arr[i]);
        }
        
        while(pq.size()>1)
        {
            int no1 = pq.poll();
            int no2 = pq.poll();
            
            iCost = no1+no2+iCost;
            
            pq.add(no1+no2);
        }
        
        return iCost;
    }
}
