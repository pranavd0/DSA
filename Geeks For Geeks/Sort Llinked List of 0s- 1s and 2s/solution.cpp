/*
 * Platform: GeeksforGeeks
 * Problem: Sort Llinked List of 0s, 1s and 2s
 * URL: https://www.geeksforgeeks.org/problems/given-a-linked-list-of-0s-1s-and-2s-sort-it/1
 * Language: C++
 * Difficulty: Medium
 * Topics: Amazon, Microsoft, MakeMyTrip, NPCI, Linked List
 * Runtime: N/A
 * Memory: N/A
 * Synced: 2026-12-14T07:41:47.454Z
 */

class Solution {
  public:
    Node* segregate(Node* head) 
    {
        Node *zeroHead = new Node(-1);
        Node *oneHead = new Node(-1);
        Node *twoHead = new Node(-1);

        Node *zero = zeroHead;
        Node *one = oneHead;
        Node *two = twoHead;

        Node *temp = head;

        while(temp != NULL)
        {
            if(temp->data == 0)
            {
                zero->next = temp;
                zero = zero->next;
            }
            else if(temp->data == 1)
            {
                one->next = temp;
                one = one->next;
            }
            else
            {
                two->next = temp;
                two = two->next;
            }

            temp = temp->next;
        }

        two->next = NULL;
        one->next = twoHead->next;
        zero->next = oneHead->next;

        Node *result = zeroHead->next;

        delete zeroHead;
        delete oneHead;
        delete twoHead;

        return result;
    }
};
