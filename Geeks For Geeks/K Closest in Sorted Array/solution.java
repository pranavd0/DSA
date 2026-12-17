/*
 * Platform: GeeksforGeeks
 * Problem: K Closest in Sorted Array
 * URL: https://www.geeksforgeeks.org/problems/k-closest-elements3619/1
 * Language: Java
 * Difficulty: Medium
 * Topics: Amazon, OYO Rooms, Arrays, Binary Search, STL, Priority Queue
 * Runtime: 1.08 s
 * Memory: N/A
 * Synced: 2026-12-17T05:59:04.824Z
 */

class Solution {
    public ArrayList<Integer> findKClosest(int[] arr, int k, int x) 
    {
        int i = 0;

        for(i = 0; i < arr.length; i++)
        {
            if(arr[i] >= x)
            {
                break;
            }
        }

        int l = i - 1;
        int r = i;

        if(i < arr.length && arr[i] == x)
        {
            r++;
        }

        ArrayList<Integer> list = new ArrayList<>();

        while(l >= 0 && r < arr.length && list.size() < k)
        {
            if((x - arr[l]) < (arr[r] - x))
            {
                list.add(arr[l]);
                l--;
            }
            else
            {
                list.add(arr[r]);
                r++;
            }
        }

        while(l >= 0 && list.size() < k)
        {
            list.add(arr[l]);
            l--;
        }

        while(r < arr.length && list.size() < k)
        {
            list.add(arr[r]);
            r++;
        }

        return list;
    }
}
