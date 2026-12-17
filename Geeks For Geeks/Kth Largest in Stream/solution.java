/*
 * Platform: GeeksforGeeks
 * Problem: Kth Largest in Stream
 * URL: https://www.geeksforgeeks.org/problems/kth-largest-element-in-a-stream2220/1
 * Language: Java
 * Difficulty: Medium
 * Topics: Flipkart, Amazon, Microsoft, OYO Rooms, Hike, Walmart, Cisco, Adobe
 * Runtime: 1.22 s
 * Memory: N/A
 * Synced: 2026-12-17T06:35:23.256Z
 */

class Solution {
    static ArrayList<Integer> kthLargest(int[] arr, int k) 
    {
        ArrayList<Integer> list = new ArrayList<Integer>();
        
        PriorityQueue<Integer> pq = new PriorityQueue<>();
        
        for(int i = 0; i< arr.length; i++)
        {
            pq.add(arr[i]);
            
            if(pq.size()>k)
            {
                pq.poll();
            }
            
            if(pq.size()<k)
            {
                list.add(-1);
            }
            
            if(pq.size()==k)
            {
                list.add(pq.peek());
            }
        }
        
        return list;
    }
}
