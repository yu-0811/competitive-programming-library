#include "SortedMultiset.cpp"
template <class T = long long> struct SortedSet : SortedMultiset<T> {
    explicit SortedSet(const vector<T>& a = {}) {
        for (auto& x : a)
            add(x);
    }
    bool add(const T& x) {
        if (this->contains(x)) return false;
        return SortedMultiset<T>::add(x);
    }
};
