class Solution {
    public String mergeAlternately(String word1, String word2) 
    {
        StringBuilder sAns = new StringBuilder();

        int iCnt = 0;
        int iCnt1 = 0;
        int iCnt2 = 0;

        while(iCnt1<word1.length() || iCnt2<word2.length())
        {
            if(iCnt2==word2.length())
            {
                while(iCnt1<word1.length())
                {
                    sAns.append(word1.charAt(iCnt1));
                    iCnt1++;
                }
                break;
            }

            if(iCnt1==word1.length())
            {
                while(iCnt2<word2.length())
                {
                    sAns.append(word2.charAt(iCnt2));
                    iCnt2++;
                }
                break;
            }

            if(iCnt%2==0)
            {
                sAns.append(word1.charAt(iCnt1));
                iCnt1++;
            }
            else
            {
                sAns.append(word2.charAt(iCnt2));
                iCnt2++;
            }

            iCnt++;
        }

        return sAns.toString();
    }
}
