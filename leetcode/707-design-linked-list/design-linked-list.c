typedef struct Node
{
    struct Node *next;
    int data;    
} MyLinkedList, *PMyLinkedList;


MyLinkedList* myLinkedListCreate() 
{
    PMyLinkedList obj = (PMyLinkedList) malloc(sizeof(MyLinkedList));

    obj->next=NULL;
    obj->data=0; 

    return obj;
}

int myLinkedListGet(PMyLinkedList obj, int index) 
{
    int iCnt = 0;
    int iValue = 0;
    PMyLinkedList temp = NULL;

    temp = obj->next;

    while(iCnt < index && temp != NULL)
    {
        temp = temp->next; 
        iCnt++;
    }

    if(temp != NULL)
    {
        iValue = temp -> data;
        return iValue; 
    }

    return -1;
}

void myLinkedListAddAtHead(PMyLinkedList obj, int val) 
{
    PMyLinkedList temp = obj->next;

    obj->next = myLinkedListCreate();
    obj-> next->next = temp;
    obj-> next->data = val;     
}

void myLinkedListAddAtTail(PMyLinkedList obj, int val) 
{
    if(obj->next == NULL)
    {
        myLinkedListAddAtHead(obj, val);
        return;
    }

    PMyLinkedList temp = obj->next;
    while(temp->next != NULL)
    {
        temp = temp->next;
    }  

    temp->next = myLinkedListCreate();
    temp->next->data = val;
}

void myLinkedListAddAtIndex(PMyLinkedList obj, int index, int val) 
{
    int iCnt = 0;
    PMyLinkedList temp = obj;

    while(iCnt < index && temp != NULL)
    {
        temp= temp->next;
        iCnt++;
    }

    if(temp == NULL)
    {
        return;
    }
    
    PMyLinkedList Next = temp->next;
    temp->next = myLinkedListCreate();
    temp->next->data = val;
    temp->next->next= Next;
   
}

void myLinkedListDeleteAtIndex(PMyLinkedList obj, int index) 
{
    if(obj->next == NULL)
    {
        return;
    }

    PMyLinkedList temp = obj;
    int iCnt = 0;

    while(iCnt < index && temp != NULL)
    {
        temp= temp->next;
        iCnt++;
    }

    if(temp == NULL || temp -> next == NULL)
    {
        return;
    }
    
    PMyLinkedList Next= temp->next->next;
    PMyLinkedList toDel = temp->next;
    temp->next = Next;
    free(toDel);

}

void myLinkedListFree(MyLinkedList* obj) 
{
    PMyLinkedList temp = obj;
    while(obj != NULL)
    {
        temp = obj->next;
        free(obj);
        obj = temp;
    }
}

/**
 * Your MyLinkedList struct will be instantiated and called as such:
 * MyLinkedList* obj = myLinkedListCreate();
 * int param_1 = myLinkedListGet(obj, index);
 
 * myLinkedListAddAtHead(obj, val);
 
 * myLinkedListAddAtTail(obj, val);
 
 * myLinkedListAddAtIndex(obj, index, val);
 
 * myLinkedListDeleteAtIndex(obj, index);
 
 * myLinkedListFree(obj);
*/
