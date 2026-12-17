class Solution {
    public List<Integer> findClosestElements(int[] arr, int k, int x) 
    {
        ArrayList<Integer> list = new ArrayList<>();

        int l = 0;
        
        for(int r = 0; r < arr.length; r++)
        {
            if(r-l==k)
            {
                if((x-arr[l])<=(arr[r]-x))
                {
                    break;
                }
                l++;
            }
        }
        
        for(int i = l; i<l+k; i++)
        {
            list.add(arr[i]);
        }
        
        return list;
    }
}
