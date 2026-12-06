int* plusOne(int* digits, int digitsSize, int* returnSize)
{
    int i = 0;

    for(i = digitsSize - 1; i >= 0; i--)
    {
        if(digits[i] < 9)
        {
            digits[i]++;
            *returnSize = digitsSize;
            return digits;
        }

        digits[i] = 0;
    }

    int *ans = (int*)calloc(digitsSize + 1, sizeof(int));

    ans[0] = 1;
    *returnSize = digitsSize + 1;

    return ans;
}
