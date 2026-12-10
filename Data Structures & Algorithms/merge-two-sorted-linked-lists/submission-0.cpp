/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */

class Solution {
public:
    ListNode* mergeTwoLists(ListNode* list1, ListNode* list2) {
        ListNode* placeholder {new ListNode()};
        ListNode* merged {placeholder};

        while (list1 || list2) {
            if (list1 && list2) {
                if (list1->val < list2->val) {
                    merged->next = list1;
                    list1 = list1->next;
                    merged = merged->next;
                    merged->next = nullptr;
                }
                else {
                    merged->next = list2;
                    list2 = list2->next;
                    merged = merged->next;
                    merged->next = nullptr;
                }
            }
            else if (list1) {
                merged->next = list1;
                break;
            }
            else {
                merged->next = list2;
                break;
            }
        }

        return placeholder->next;
    }
};
