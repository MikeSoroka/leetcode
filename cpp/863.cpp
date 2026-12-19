/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode(int x) : val(x), left(NULL), right(NULL) {}
 * };
 */
class Solution {
public:
    void fillChildren(TreeNode* cur_node, int curr_dist, std::unordered_set<int>& path, std::vector<int>& res, int k) {
        if (path.contains(cur_node->val)) curr_dist -= 2;
        if (curr_dist == k) res.push_back(cur_node->val);

        if (cur_node->left != nullptr) {
            fillChildren(cur_node->left, curr_dist + 1, path, res, k);
        }
        if (cur_node->right != nullptr) {
            fillChildren(cur_node->right, curr_dist + 1, path, res, k);
        }
    }

    bool findTarget(TreeNode* cur, TreeNode* target, std::unordered_set<int>& path) {
        path.insert(cur->val);
        if (target->val == cur->val) return true;
        if (cur->left != nullptr && findTarget(cur->left, target, path)) return true;
        if (cur->right != nullptr && findTarget(cur->right, target, path)) return true;
        path.erase(cur->val);

        return false;
    }

    vector<int> distanceK(TreeNode* root, TreeNode* target, int k) {
        std::unordered_set<int> path;
        findTarget(root, target, path);
        path.erase(root->val);

        std::vector<int> res;
        fillChildren(root, path.size(), path, res, k);

        return res;
    }
};