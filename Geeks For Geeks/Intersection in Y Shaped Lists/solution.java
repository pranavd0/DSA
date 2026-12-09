/*
 * Platform: GeeksforGeeks
 * Problem: Intersection in Y Shaped Lists
 * URL: https://www.geeksforgeeks.org/problems/intersection-point-in-y-shapped-linked-lists/1
 * Language: Java
 * Difficulty: Medium
 * Topics: VMWare, Flipkart, Accolite, Amazon, Microsoft, Snapdeal, D-E-Shaw, FactSet
 * Runtime: 0.57 s
 * Memory: N/A
 * Synced: 2026-12-09T06:44:04.347Z
 */

/* Structure of a Linked List node
class Node {
    int data;
    Node next;

    Node(int d) {
        data = d;
        next = null;
    }
}*/

class Solution {
    public Node intersectPoint(Node head1, Node head2) 
    {
        HashSet<Node> set = new HashSet<Node>();
        
        Node curr1 = head1;
        Node curr2 = head2;
        Node merge = null;
        
        while(curr1!=null)
        {
            set.add(curr1);
            curr1=curr1.next;
        }
        
        while(curr2!=null)
        {
            if(set.contains(curr2))
            {
                merge= curr2;
                break;
            }
            else
            {
                curr2=curr2.next;
            }
        }
        
        return merge;
    }
}
