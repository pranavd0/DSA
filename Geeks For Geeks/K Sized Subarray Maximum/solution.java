/*
 * Platform: GeeksforGeeks
 * Problem: K Sized Subarray Maximum
 * URL: https://www.geeksforgeeks.org/problems/maximum-of-all-subarrays-of-size-k3101/1
 * Language: Java
 * Difficulty: Medium
 * Topics: Flipkart, Amazon, Microsoft, Directi, Google, NPCI, sliding-window, Arrays
 * Runtime: 3.65 s
 * Memory: N/A
 * Synced: 2026-12-18T19:07:25.384Z
 */

class Solution {
    public ArrayList<Integer> maxOfSubarrays(int[] arr, int k) {
        int l = 0;

        Deque<Integer> dq = new ArrayDeque<>();
        ArrayList<Integer> list = new ArrayList<>();

        for(int r = 0; r < arr.length; r++)
        {
            while(!dq.isEmpty() && arr[dq.peekLast()] <= arr[r])
            {
                dq.pollLast();
            }

            dq.offerLast(r);

            if(r-l+1 == k)
            {
                list.add(arr[dq.peekFirst()]);

                if(dq.peekFirst() == l)
                {
                    dq.pollFirst();
                }

                l++;
            }
        }

        return list;
    }
}
