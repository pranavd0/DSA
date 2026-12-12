class Solution {
    public int twoEggDrop(int n) 
    {
        int iSum = 1;
        int iCount = 1;

        while(iSum < n)
        {
            iCount++;
            iSum = iCount*(iCount + 1)/2;
        } 

        return iCount;    
    }
}
