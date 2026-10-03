#include "region_tree.hpp"

#include <algorithm>

std::size_t RegionNode::leaf_count() const {
    if (is_leaf()) {
        return 1;
    }
    return left->leaf_count() + right->leaf_count();
}

std::size_t RegionNode::depth() const {
    if (is_leaf()) {
        return 0;
    }
    return 1 + std::max(left->depth(), right->depth());
}

const RegionNode *RegionNode::leaf_holding(Cell c) const {
    if (!holds(c)) {
        return nullptr;
    }
    const RegionNode *node = this;
    while (!node->is_leaf()) {
        node = node->left->holds(c) ? node->left.get() : node->right.get();
    }
    return node;
}
