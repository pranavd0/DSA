class Solution {
    public int findKthPositive(int[] arr, int k) 
    {
        HashSet<Integer> set = new HashSet<>();

        for(int i = 0; i< arr.length; i++)
        {
            set.add(arr[i]);
        }   

        for(int i= 1; i<=k; i++)
        {
            if(set.contains(i))
            {
                k++;
            }
        }

        return k;
    }
}
