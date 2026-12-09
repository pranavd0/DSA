typedef struct ListNode node;

struct ListNode* mergeTwoLists(struct ListNode* list1, struct ListNode* list2)
{
    node *curr1 = list1;
    node *curr2 = list2;
    node *head;
    node *tail;

    if (curr1 == NULL)
        return curr2;
    if (curr2 == NULL)
        return curr1;

    // Choose the first node and advance its input pointer.
    if (curr1->val <= curr2->val)
    {
        head = curr1;
        curr1 = curr1->next;
    }
    else
    {
        head = curr2;
        curr2 = curr2->next;
    }

    tail = head;

    while (curr1 != NULL && curr2 != NULL)
    {
        if (curr1->val <= curr2->val)
        {
            tail->next = curr1;
            curr1 = curr1->next;
        }
        else
        {
            tail->next = curr2;
            curr2 = curr2->next;
        }

        tail = tail->next;
    }

    // The remaining nodes are already sorted.
    tail->next = (curr1 != NULL) ? curr1 : curr2;

    return head;
}
