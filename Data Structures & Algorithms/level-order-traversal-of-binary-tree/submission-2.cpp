/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */

class Solution {
public:
    vector<vector<int>> levelOrder(TreeNode* root) {
        if (!root) return {};

        std::vector<std::vector<int>> ans;
        std::queue<TreeNode*> q;
        q.push(root);
        
        while (!q.empty()) {
            int currLen = q.size();
            std::vector<int> currLayer;
            while (currLen--) {
                TreeNode* front = q.front();
                q.pop();
                currLayer.emplace_back(front->val);
                if (front->left) q.push(front->left);
                if (front->right) q.push(front->right);
            }
            ans.emplace_back(currLayer);
        }

        return ans;
    }
};
